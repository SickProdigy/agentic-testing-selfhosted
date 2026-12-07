"""Publish a model-edited Git workspace through the configured Gitea MCP service."""

from pathlib import Path, PurePosixPath
import hashlib, json, subprocess, re, socket

PREFIX = "mcp__gitea__"
TOOLSET = "gitea-workspace"


def decode(value):
    for _ in range(6):
        if isinstance(value, str):
            try:
                value = json.loads(value)
                continue
            except ValueError:
                return value
        if isinstance(value, dict) and ("error" in value or value.get("isError")):
            raise RuntimeError(str(value))
        if isinstance(value, dict) and set(value) == {"result"}:
            value = value["result"]
            continue
        return value
    raise RuntimeError("Unexpected nested MCP result")


def request_regression_receipt(socket_path, baseline, files):
    request = json.dumps({"baseline": baseline, "files": files}, ensure_ascii=False)
    try:
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as channel:
            channel.settimeout(300)
            channel.connect(socket_path)
            channel.sendall(request.encode() + b"\n")
            with channel.makefile("rb") as stream:
                reply = json.loads(stream.readline(16384))
    except (OSError, ValueError) as error:
        raise ValueError(
            "Regression verification unavailable: " + str(error)
        ) from error
    if not isinstance(reply, dict):
        raise ValueError("Invalid regression receipt")
    if "error" in reply:
        raise ValueError(str(reply["error"]))
    receipt = reply.get("receipt")
    if (
        not isinstance(receipt, dict)
        or receipt.get("submitted_passed") is not True
        or receipt.get("old_code_failed") is not True
    ):
        raise ValueError("Incomplete regression receipt")
    return receipt


class Publisher:
    def __init__(
        self,
        root,
        baseline_ref,
        transport,
        allowed_upstreams,
        allowed_paths,
        public_url="https://forge.example",
        allowed_path_prefixes=(),
        explicit_object_ids=False,
        regression_socket=None,
    ):
        self.root = Path(root).resolve()
        self.baseline = baseline_ref
        self.transport = transport
        self.allowed = frozenset(allowed_upstreams)
        self.paths = frozenset(allowed_paths)
        self.public = public_url.rstrip("/")
        self.last = None
        self.prefixes = tuple(allowed_path_prefixes or ())
        if type(explicit_object_ids) is not bool:
            raise ValueError("explicit_object_ids must be a boolean")
        self.explicit_object_ids = explicit_object_ids
        self.regression_socket = regression_socket
        for prefix in self.prefixes:
            if (
                not isinstance(prefix, str)
                or not prefix.endswith("/")
                or PurePosixPath(prefix).is_absolute()
                or not PurePosixPath(prefix).parts
                or ".." in PurePosixPath(prefix).parts
                or ".git" in PurePosixPath(prefix).parts
                or chr(92) in prefix
                or prefix != str(PurePosixPath(prefix)) + "/"
            ):
                raise ValueError(
                    "Allowed path prefixes must be normalized relative directory paths ending in /"
                )

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.root), *args])

    def native(self, name, args):
        return decode(self.transport(PREFIX + name, args))

    def tree_ref(self, owner, repo, branch):
        if len(branch) != 40:
            return branch
        return self.branch_commit(owner, repo, branch)

    def branch_commit(self, owner, repo, branch):
        previous = None
        for page in range(1, 51):
            rows = self.native(
                "branch_read",
                {
                    "method": "list",
                    "owner": owner,
                    "repo": repo,
                    "per_page": 100,
                    "page": page,
                },
            )
            if not isinstance(rows, list):
                raise ValueError("Missing branch metadata for tree lookup")
            signature = tuple(row.get("name") for row in rows)
            if rows and signature == previous:
                raise ValueError("Branch pagination did not advance")
            previous = signature
            for row in rows:
                if row.get("name") != branch:
                    continue
                commit = row.get("commit")
                sha = row.get("commit_sha") or (
                    commit.get("sha") or commit.get("id")
                    if isinstance(commit, dict)
                    else None
                )
                if not isinstance(sha, str) or not re.fullmatch(
                    r"[0-9a-fA-F]{40}", sha
                ):
                    raise ValueError("Missing branch commit SHA")
                return sha
            if len(rows) < 100:
                break
        raise ValueError("Branch not found for tree lookup: " + branch)

    def tree(self, owner, repo, branch, *, resolved_ref=None, manifest=None):
        tree_ref = (
            self.tree_ref(owner, repo, branch) if resolved_ref is None else resolved_ref
        )
        if resolved_ref is not None and not re.fullmatch(
            r"[0-9a-fA-F]{40}", resolved_ref
        ):
            raise ValueError("Invalid resolved commit SHA")
        files = {}
        seen = 0
        previous = None
        for page in range(1, 51):
            value = self.native(
                "get_repository_tree",
                {
                    "owner": owner,
                    "repo": repo,
                    "tree_sha": tree_ref,
                    "recursive": True,
                    "per_page": 100,
                    "page": page,
                },
            )
            if not isinstance(value, dict) or not isinstance(value.get("tree"), list):
                raise ValueError("Missing remote tree metadata")
            entries = value["tree"]
            signature = tuple((e.get("path"), e.get("sha")) for e in entries)
            if entries and signature == previous:
                raise ValueError("Remote tree pagination did not advance")
            previous = signature
            seen += len(entries)
            for entry in entries:
                if manifest is not None and entry.get("type") != "tree":
                    manifest.append([entry["path"], entry["mode"], entry["sha"]])
                if entry.get("type") == "blob":
                    if not isinstance(entry.get("path"), str) or not entry.get("sha"):
                        raise ValueError("Invalid remote blob metadata")
                    files[entry["path"]] = {"sha": entry["sha"]}
            total = value.get("total_count")
            if type(total) is int:
                if seen >= total:
                    return files
                if not entries:
                    raise ValueError("Incomplete remote tree pagination")
            elif len(entries) < 100 and not value.get("truncated"):
                return files
        raise ValueError(
            "Remote tree exceeds the small-task publisher limit of 5000 entries"
        )

    def publish(
        self, fork_owner, fork_repo, branch_name, commit_message, *, continuation=None
    ):
        if not commit_message or not branch_name:
            raise ValueError("Branch and commit message are required")
        actual = Path(
            self.git("rev-parse", "--show-toplevel").decode().strip()
        ).resolve()
        if actual != self.root:
            raise ValueError("Workspace root must be the selected Git repository root")
        me = self.native("get_me", {})
        if fork_owner != me.get("login"):
            raise ValueError("Fork owner must be the authenticated automation account")
        info = self.native(
            "repo_read", {"method": "get", "owner": fork_owner, "repo": fork_repo}
        )
        parent = info.get("parent")
        parent = parent.get("full_name") if isinstance(parent, dict) else parent
        if not info.get("fork") or parent not in self.allowed:
            raise ValueError("Unapproved fork parent")
        if branch_name == info.get("default_branch"):
            raise ValueError("Never publish into the fork default branch")
        names = set(
            self.git("diff", "--name-only", "--no-renames", "-z", self.baseline)
            .decode()
            .strip("\0")
            .split("\0")
        )
        names.update(
            self.git("ls-files", "--others", "--exclude-standard", "-z")
            .decode()
            .strip("\0")
            .split("\0")
        )
        names.discard("")
        before = self.tree(
            fork_owner,
            fork_repo,
            branch_name,
            resolved_ref=continuation["sha"] if continuation else None,
        )
        if continuation:
            if parent != continuation["upstream"]:
                raise ValueError("PR head fork parent differs from selected upstream")
            baseline_tree = {}
            for row in self.git("ls-tree", "-rz", self.baseline).split(b"\0"):
                if row:
                    metadata, path = row.split(b"\t", 1)
                    baseline_tree[path.decode()] = metadata.split()[2].decode()
            # Include previously published paths even when the user restored a baseline file.
            reversions = {
                path
                for path in before.keys() | baseline_tree.keys()
                if path not in names
                and before.get(path, {}).get("sha") != baseline_tree.get(path)
            }
            if (
                reversions
                and subprocess.run(
                    [
                        "git",
                        "-C",
                        str(self.root),
                        "merge-base",
                        "--is-ancestor",
                        continuation["sha"],
                        "HEAD",
                    ],
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                ).returncode
            ):
                raise ValueError(
                    "Workspace is missing previous PR changes. Start from its verified head before reverting paths."
                )
            names.update(reversions)
        if not names:
            raise ValueError("No workspace changes to publish")
        if len(names) > 20:
            raise ValueError("Too many files for the selected small-task publisher")
        files = []
        expected = {}
        for name in sorted(names):
            path = PurePosixPath(name)
            local = self.root / name
            if (
                path.is_absolute()
                or ".." in path.parts
                or ".git" in path.parts
                or "\\" in name
            ):
                raise ValueError("Invalid workspace path")
            if (
                name not in self.paths
                and not any(name.startswith(prefix) for prefix in self.prefixes)
                and not (name.startswith("tests/") and name.endswith(".py"))
            ):
                raise ValueError("File outside the configured task scope: " + name)
            if any(
                self.root.joinpath(*path.parts[:i]).is_symlink()
                for i in range(1, len(path.parts) + 1)
            ) or not local.resolve().is_relative_to(self.root):
                raise ValueError("Symlink/outside-workspace file is not publishable")
            remote = before.get(name)
            entry = {"path": name}
            if remote is not None:
                if not isinstance(remote, dict) or not remote.get("sha"):
                    raise ValueError("Missing remote file SHA")
                entry["sha"] = remote["sha"]
            if local.exists():
                if not local.is_file():
                    raise ValueError("Only regular files may be published")
                data = local.read_bytes()
                if len(data) > 200000:
                    raise ValueError("File too large")
                entry["content"] = data.decode("utf-8")
                expected[name] = hashlib.sha1(
                    b"blob " + str(len(data)).encode() + b"\0" + data
                ).hexdigest()
            else:
                if remote is None and not continuation:
                    raise ValueError("Deleted file is already absent remotely")
                entry["delete"] = True
                expected[name] = None
            files.append(entry)
        fingerprint = hashlib.sha256(
            json.dumps(
                [fork_owner, fork_repo, branch_name, expected], sort_keys=True
            ).encode()
        ).hexdigest()
        if fingerprint == self.last:
            raise ValueError("These exact workspace changes were already published")
        writes = files
        if continuation:
            writes = [
                entry
                for entry in files
                if expected[entry["path"]] != before.get(entry["path"], {}).get("sha")
            ]
            if not writes:
                raise ValueError("The PR already contains these workspace changes")
        receipt = None
        if self.regression_socket:
            receipt = request_regression_receipt(
                self.regression_socket, self.baseline, files
            )
        if continuation:
            if (
                self.pr_target(continuation["number"], continuation["sha"])
                != continuation
                or self.branch_commit(fork_owner, fork_repo, branch_name)
                != continuation["sha"]
            ):
                raise ValueError(
                    "PR moved during workspace verification. Inspect the PR before retrying."
                )
        result = self.native(
            "create_or_update_file",
            {
                "owner": fork_owner,
                "repo": fork_repo,
                "branch_name": branch_name,
                "message": commit_message,
                "files": writes,
            },
        )
        verified = []
        verified_commit = None
        if self.explicit_object_ids:
            try:
                verified_commit = self.branch_commit(fork_owner, fork_repo, branch_name)
            except (ValueError, RuntimeError) as error:
                raise RuntimeError(
                    "Write returned but remote commit metadata could not be verified: "
                    + str(error)
                ) from error
        manifest = [] if continuation and receipt else None
        after = (
            self.tree(
                fork_owner,
                fork_repo,
                branch_name,
                resolved_ref=verified_commit,
                manifest=manifest,
            )
            if self.explicit_object_ids
            else self.tree(fork_owner, fork_repo, branch_name)
        )
        if manifest is not None:
            digest = hashlib.sha256(
                json.dumps(sorted(manifest), separators=(",", ":")).encode()
            ).hexdigest()
            if receipt.get("tested_tree") != digest:
                raise RuntimeError(
                    "Write returned but PR tree differs from the tested workspace"
                )
        for name, sha in expected.items():
            remote = after.get(name)
            if sha is None:
                if remote is not None:
                    raise RuntimeError(
                        "Commit returned but deletion verification failed: " + name
                    )
            elif not isinstance(remote, dict) or remote.get("sha") != sha:
                raise RuntimeError(
                    "Commit returned but blob verification failed: " + name
                )
            verified.append(
                {
                    "path": name,
                    "verified": True,
                    ("blob_sha" if self.explicit_object_ids else "sha"): sha,
                    "url": self.public
                    + "/"
                    + fork_owner
                    + "/"
                    + fork_repo
                    + "/src/branch/"
                    + branch_name
                    + "/"
                    + name,
                }
            )
        self.last = fingerprint
        response = {
            "ok": True,
            "result": result,
            "files": verified,
            "checks_executed_by_this_tool": bool(receipt),
        }
        if receipt:
            response["regression_receipt"] = receipt
        if self.explicit_object_ids:
            response.update(
                verified_commit_sha=verified_commit,
                commit_url=self.public
                + "/"
                + fork_owner
                + "/"
                + fork_repo
                + "/commit/"
                + verified_commit,
            )
        return response

    def pr_target(self, number, expected_head):
        if len(self.allowed) != 1 or not self.explicit_object_ids:
            raise ValueError(
                "PR continuation requires one selected upstream and explicit commit IDs"
            )
        if (
            type(number) is not int
            or number < 1
            or not isinstance(expected_head, str)
            or not re.fullmatch(r"[a-f0-9]{40}", expected_head)
        ):
            raise ValueError(
                "Use the upstream pull_number and the verified PR head SHA"
            )
        (upstream,) = self.allowed
        owner, repo = upstream.split("/")
        pr = self.native(
            "pull_request_read",
            dict(method="get", owner=owner, repo=repo, pull_number=number),
        )
        if (
            pr.get("number") != number
            or pr.get("state") != "open"
            or pr.get("merged") is not False
            or ((pr.get("base") or {}).get("repo") or {}).get("full_name") != upstream
        ):
            raise ValueError("Expected an open PR against the selected upstream")
        head = pr.get("head") or {}
        fork = (head.get("repo") or {}).get("full_name") or ""
        if (
            fork.count("/") != 1
            or not head.get("ref")
            or head.get("sha") != expected_head
        ):
            raise ValueError(
                "PR head is missing or changed. Read the existing PR before retrying."
            )
        return dict(
            upstream=upstream,
            number=number,
            fork=fork,
            branch=head["ref"],
            sha=expected_head,
        )

    def update_pr(self, pull_number, expected_head_sha, commit_message):
        target = self.pr_target(pull_number, expected_head_sha)
        owner, repo = target["fork"].split("/")
        response = self.publish(
            owner, repo, target["branch"], commit_message, continuation=target
        )
        sha = response["verified_commit_sha"]
        url = f"{self.public}/{target['upstream']}/pulls/{pull_number}"
        try:
            final = self.pr_target(pull_number, sha)
            if final != dict(target, sha=sha) or sha == expected_head_sha:
                raise ValueError("PR did not advance on its original head branch")
            history = self.native(
                "commit_read",
                dict(
                    method="list", owner=owner, repo=repo, sha=sha, page=1, per_page=100
                ),
            )
            ids = [row["sha"] for row in history]
            if ids[:1] != [sha] or expected_head_sha not in ids[1:]:
                raise ValueError(
                    "Unable to verify that the previous PR head is an ancestor"
                )
        except (ValueError, RuntimeError, TypeError, KeyError) as error:
            raise RuntimeError(
                f"Write returned. Inspect existing PR {url} before retrying: {error}"
            ) from error
        return dict(
            response,
            upstream=target["upstream"],
            pull_number=pull_number,
            pr_url=url,
            previous_head_sha=expected_head_sha,
            verified_head_sha=sha,
        )

    def continuation_context(self, conversation_history=(), **kwargs):
        calls = {}
        targets = {}
        for message in conversation_history or ():
            if not isinstance(message, dict):
                continue
            if message.get("role") == "assistant":
                for call in message.get("tool_calls") or ():
                    function = call.get("function") or {}
                    if call.get("id"):
                        calls[call["id"]] = function.get("name")
            if message.get("role") != "tool":
                continue
            name = calls.get(message.get("tool_call_id"))
            if name not in ("gitea_create_pull_request", "gitea_publish_pr_update"):
                continue
            try:
                row = decode(message.get("content"))
                upstream = (
                    row.get("upstream")
                    if name == "gitea_publish_pr_update"
                    else row["base"]["repo"]["full_name"]
                )
                number = row.get("pull_number") or row.get("number")
                sha = row["verified_head_sha"]
                if (
                    upstream in self.allowed
                    and type(number) is int
                    and number > 0
                    and re.fullmatch(r"[0-9a-f]{40}", sha)
                ):
                    targets[(upstream, number)] = sha
            except (AttributeError, KeyError, TypeError, ValueError, RuntimeError):
                continue
        if targets:
            records = [
                dict(upstream=u, pull_number=n, expected_head_sha=s)
                for (u, n), s in targets.items()
            ]
            return {
                "context": "Verified PRs from this conversation: "
                + json.dumps(records)
                + ". For requested code changes on an existing PR, edit and test locally, then use gitea_publish_pr_update on that PR."
            }

    def handle_update(self, args):
        try:
            return json.dumps(self.update_pr(**args), ensure_ascii=False)
        except (
            TypeError,
            ValueError,
            RuntimeError,
            subprocess.CalledProcessError,
            UnicodeError,
        ) as error:
            return json.dumps({"error": str(error)})

    def handle(self, args):
        try:
            if "continuation" in args:
                raise ValueError("Use the PR update tool for a continuation")
            return json.dumps(self.publish(**args), ensure_ascii=False)
        except (
            TypeError,
            ValueError,
            RuntimeError,
            subprocess.CalledProcessError,
            UnicodeError,
        ) as e:
            return json.dumps({"error": str(e)})


def register(ctx):
    from tools.registry import registry

    root = ctx.get_config("workspace_root", "")
    baseline = ctx.get_config("baseline_ref", "")
    if not root or not baseline:
        raise ValueError(
            "gitea-workspace requires an explicit selected workspace root and baseline ref"
        )
    p = Publisher(
        root,
        baseline,
        registry.dispatch,
        ctx.get_config("allowed_upstream_repositories", []),
        ctx.get_config("allowed_paths", []),
        ctx.get_config("public_url", ""),
        allowed_path_prefixes=ctx.get_config("allowed_path_prefixes", []),
        explicit_object_ids=ctx.get_config("explicit_object_ids", False),
        regression_socket=ctx.get_config("regression_socket", None),
    )
    schema = {
        "name": "gitea_commit_workspace",
        "description": "Commit the selected local Git workspace changes to an existing personal-fork feature branch through Gitea MCP. Includes committed and uncommitted changes since the frozen baseline. Verifies remote blob hashes. Does not run tests: execute appropriate checks before publishing.",
        "parameters": {
            "type": "object",
            "properties": {
                k: {"type": "string", "minLength": 1}
                for k in ["fork_owner", "fork_repo", "branch_name", "commit_message"]
            },
            "required": ["fork_owner", "fork_repo", "branch_name", "commit_message"],
            "additionalProperties": False,
        },
    }
    if p.regression_socket:
        schema["description"] = (
            "Publish tested workspace changes to the personal-fork feature branch through Gitea MCP. The configured project checker requires an effective regression that fails on the original code and passes on the submitted code. Fix a rejected regression and retry. Verifies remote blobs."
        )
    ctx.register_tool(
        name=schema["name"], toolset=TOOLSET, schema=schema, handler=p.handle
    )

    if p.explicit_object_ids and len(p.allowed) == 1:
        update = {
            "name": "gitea_publish_pr_update",
            "description": "Publish tested local code changes to an existing upstream PR. Uses its actual personal-fork branch and verifies the same PR advanced. Use this for code follow-ups on a PR.",
            "parameters": {
                "type": "object",
                "properties": {
                    "pull_number": {"type": "integer", "minimum": 1},
                    "expected_head_sha": {
                        "type": "string",
                        "pattern": "^[a-f0-9]{40}$",
                        "description": "Commit SHA from the last verified PR head.",
                    },
                    "commit_message": {"type": "string", "minLength": 1},
                },
                "required": ["pull_number", "expected_head_sha", "commit_message"],
                "additionalProperties": False,
            },
        }
        ctx.register_tool(
            name=update["name"], toolset=TOOLSET, schema=update, handler=p.handle_update
        )
        ctx.register_hook("pre_llm_call", p.continuation_context)
