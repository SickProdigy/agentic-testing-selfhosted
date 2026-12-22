"""Run a project's proposed unittest changes on the original and submitted code.

The operator runs this outside Hermes. Only its private Unix socket is shared
with the selected gateway. Each suite runs in a fresh, offline Docker container.
"""

import argparse
import ast
import hashlib
import io
import inspect
import json
import os
from pathlib import Path, PurePosixPath
import re
import socketserver
import subprocess
import tarfile
import uuid

MAX_REQUEST = 8_000_000


def normalized(name):
    path = PurePosixPath(name)
    if (
        not path.parts
        or str(path) != name
        or path.is_absolute()
        or any(part in {".git", ".."} for part in path.parts)
        or "\\" in name
    ):
        raise ValueError("Invalid project path")
    return path


def load_commit(repository, sha):
    if not re.fullmatch(r"[a-f0-9]{40}", sha):
        raise ValueError("Select the full baseline commit SHA")
    listing = subprocess.check_output(["git", "-C", repository, "ls-tree", "-rz", sha])
    files = {}
    for record in listing.split(b"\0"):
        if not record:
            continue
        metadata, raw_name = record.split(b"\t", 1)
        mode, kind, blob = metadata.split()
        if kind != b"blob" or mode not in (b"100644", b"100755"):
            raise ValueError("The unittest receipt supports regular project files only")
        name = str(normalized(raw_name.decode("utf-8")))
        content = subprocess.check_output(
            ["git", "-C", repository, "cat-file", "blob", blob]
        )
        files[name] = (content, int(mode, 8))
    return files


def public_signature(files, target):
    """Read a selected top-level Python function without running project code."""
    filename, sep, name = target.partition(":")
    if not sep or not name.isidentifier() or normalized(filename).suffix != ".py":
        raise ValueError("Expected a public function as path/to/module.py:function")
    if filename not in files:
        raise ValueError("Missing public function source: " + target)
    try:
        module = ast.parse(files[filename][0], filename)
    except (SyntaxError, ValueError) as exc:
        raise ValueError("Cannot parse public function source: " + target) from exc
    definitions = [
        node
        for node in module.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        and node.name == name
    ]
    if len(definitions) != 1 or definitions[0].decorator_list:
        raise ValueError("Expected one undecorated top-level function: " + target)
    args = definitions[0].args
    param = inspect.Parameter
    parameters = []
    fixed = args.posonlyargs + args.args
    for index, arg in enumerate(fixed):
        kind = (
            param.POSITIONAL_ONLY
            if index < len(args.posonlyargs)
            else param.POSITIONAL_OR_KEYWORD
        )
        default = param.empty if index < len(fixed) - len(args.defaults) else None
        parameters.append(param(arg.arg, kind, default=default))
    if args.vararg:
        parameters.append(param(args.vararg.arg, param.VAR_POSITIONAL))
    for arg, default in zip(args.kwonlyargs, args.kw_defaults):
        parameters.append(
            param(
                arg.arg,
                param.KEYWORD_ONLY,
                default=param.empty if default is None else None,
            )
        )
    if args.kwarg:
        parameters.append(param(args.kwarg.arg, param.VAR_KEYWORD))
    return inspect.Signature(parameters)


def check_public_calls(original, edited, target):
    """Verify that representative calls accepted by the baseline still bind."""
    before = public_signature(original, target)
    after = public_signature(edited, target)
    param = inspect.Parameter
    params = list(before.parameters.values())
    positional = [
        p
        for p in params
        if p.kind in (param.POSITIONAL_ONLY, param.POSITIONAL_OR_KEYWORD)
    ]
    named = [
        p for p in params if p.kind in (param.POSITIONAL_OR_KEYWORD, param.KEYWORD_ONLY)
    ]
    extra = any(p.kind == param.VAR_POSITIONAL for p in params)
    keywords = any(p.kind == param.VAR_KEYWORD for p in params)
    extra_name = "extra_keyword"
    while extra_name in before.parameters or extra_name in after.parameters:
        extra_name += "_"
    for count in range(len(positional) + 1 + int(extra)):
        for include_optional in (False, True):
            values = [None] * count
            occupied = {p.name for p in positional[:count]}
            kwargs = {
                p.name: None
                for p in named
                if p.name not in occupied
                and (include_optional or p.default is param.empty)
            }
            if include_optional and keywords:
                kwargs[extra_name] = None
            try:
                before.bind(*values, **kwargs)
            except TypeError:
                continue
            try:
                after.bind(*values, **kwargs)
            except TypeError as exc:
                raise ValueError(
                    f"Existing call to {target} with {count} positional and "
                    f"keyword arguments {sorted(kwargs)} is no longer accepted: {exc}"
                ) from exc


def pack(files):
    stream = io.BytesIO()
    with tarfile.open(fileobj=stream, mode="w") as archive:
        for name, (data, mode) in files.items():
            info = tarfile.TarInfo(name)
            info.mode = mode
            info.size = len(data)
            archive.addfile(info, io.BytesIO(data))
    return stream.getvalue()


def suite(files, settings):
    name = "hermes-unittest-" + uuid.uuid4().hex
    command = [
        "docker",
        "run",
        "--rm",
        "-i",
        "--name",
        name,
        "--network",
        "none",
        "--log-driver",
        "none",
        "--cap-drop",
        "ALL",
        "--security-opt",
        "no-new-privileges",
        "--read-only",
        "--memory",
        "768m",
        "--cpus",
        "1",
        "--pids-limit",
        "64",
        "--user",
        "1000:1000",
        "--tmpfs",
        ("/tmp:rw,exec,nosuid,nodev,size=128m" if getattr(settings, "compiled_tests", False)
         else "/tmp:rw,nosuid,nodev,size=32m"),
        "--tmpfs",
        "/case:rw,nosuid,nodev,size=32m,mode=1777",
        "-w",
        "/case",
        "-e",
        "PYTHONPATH=/case",
        "-e",
        "PYTHONDONTWRITEBYTECODE=1",
    ]
    for mount in settings.dependency_mount:
        command += ["--mount", "type=bind," + mount + ",readonly"]
    # Capture a bounded log in the tmpfs, while preserving the unittest exit code.
    script = (
        "tar -xf - || exit 70\n"
        'python3 -m unittest discover -s "$1" -v > /tmp/tests.log 2>&1\n'
        'status=$?\ntail -c 6000 /tmp/tests.log\nexit "$status"'
    )
    command += [
        "--entrypoint",
        "/bin/sh",
        settings.image,
        "-c",
        script,
        "suite",
        settings.tests,
    ]
    try:
        run = subprocess.run(
            command,
            input=pack(files),
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            timeout=90,
        )
    except subprocess.TimeoutExpired:
        subprocess.run(["docker", "rm", "-f", name], capture_output=True, timeout=20)
        raise ValueError("Unit tests exceeded 90 seconds")
    output = run.stdout.decode(errors="replace")
    return parse_suite(run.returncode, output)


def parse_suite(status, output):
    counts = re.findall(r"^Ran (\d+) tests? in ", output, re.MULTILINE)
    count = int(counts[-1]) if counts else 0
    if not count or status not in (0, 1):
        raise ValueError("Unit test execution failed: " + output[-900:])
    passed = (
        status == 0
        and re.search(r"^OK(?: \(.*\))?\s*$", output, re.MULTILINE) is not None
    )
    failed = (
        status == 1
        and re.search(r"^FAILED \(.*\)\s*$", output, re.MULTILINE) is not None
    )
    if not passed and not failed:
        raise ValueError("Unrecognized unittest result: " + output[-900:])
    return count, passed, output[-900:]


def tested_tree_digest(files):
    """Fingerprint the entire tested Git tree, including executable bits."""
    entries = []
    for name, (data, mode) in sorted(files.items()):
        blob = hashlib.sha1(
            b"blob " + str(len(data)).encode() + b"\0" + data
        ).hexdigest()
        entries.append([name, "100755" if mode & 0o111 else "100644", blob])
    return hashlib.sha256(
        json.dumps(entries, separators=(",", ":")).encode()
    ).hexdigest()


def verify(request, original, settings):
    if request["baseline"] != settings.baseline:
        raise ValueError("Verification service has a different baseline")
    edited = original.copy()
    red = original.copy()
    test_changes = []
    entries = request["files"]
    if not isinstance(entries, list) or not 1 <= len(entries) <= 20:
        raise ValueError("Expected 1–20 workspace changes")
    for item in entries:
        name = item["path"]
        path = normalized(name)
        is_test = (
            settings.tests == "." or path.is_relative_to(settings.tests)
        ) and path.match("test*.py")
        if "content" in item:
            data = item["content"].encode("utf-8")
            if len(data) > 200000:
                raise ValueError("File exceeds the workspace publisher limit")
            edited[name] = (data, original.get(name, (None, 0o644))[1])
            if is_test:
                red[name] = edited[name]
                if red[name] != original.get(name):
                    test_changes.append(name)
        elif item.get("delete") is True:
            edited.pop(name, None)
            if is_test:
                red.pop(name, None)
        else:
            raise ValueError("Missing workspace file contents")
    if not test_changes:
        raise ValueError(
            "Add a discoverable regression test for the reported behavior before publishing."
        )
    public_calls = getattr(settings, "preserve_public_call", ())
    for target in public_calls:
        check_public_calls(original, edited, target)
    count, passed, detail = suite(original, settings)
    if not passed:
        raise ValueError("The baseline suite already fails. " + detail)
    red_count, red_pass, red_detail = suite(red, settings)
    if red_pass:
        raise ValueError(
            "Your tests also pass against the original code. Exercise the failing behavior through its real entry point, then publish again."
        )
    final_count, final_pass, detail = suite(edited, settings)
    if not final_pass or final_count < count:
        raise ValueError("Submitted suite failed or lost original coverage. " + detail)
    # These are unittest outcomes, including subtests. Their sum need not be
    # the number of distinct methods added to the project.
    old_outcomes = {}
    summary = re.search(r"^FAILED \(([^()\n]+)\)\s*\Z", red_detail, re.MULTILINE)
    if summary:
        fields = dict(re.findall(r"(?:^|, )([a-zA-Z ]+)=(\d+)(?=,|$)", summary[1]))
        old_outcomes = {
            "old_code_unittest_failures": int(fields.get("failures", 0)),
            "old_code_unittest_errors": int(fields.get("errors", 0)),
        }
    if public_calls:
        old_outcomes["verified_public_call_forms"] = list(public_calls)
    return {
        **old_outcomes,
        "tested_tree": tested_tree_digest(edited),
        "baseline_tests": count,
        "old_code_with_proposed_tests": red_count,
        "old_code_failed": True,
        "submitted_tests": final_count,
        "submitted_passed": True,
        "changed_tests": test_changes,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compiled-tests", action="store_true",
                        help="Allow offline C++ and .NET suites to execute temporary builds")
    for key in ("socket", "repository", "baseline", "image", "tests"):
        parser.add_argument("--" + key, required=True)
    parser.add_argument(
        "--dependency-mount",
        action="append",
        default=[],
        help="Operator-supplied src=HOST_PATH,dst=PACKAGE_PATH",
    )
    parser.add_argument(
        "--preserve-public-call",
        action="append",
        default=[],
        metavar="PATH:FUNCTION",
        help="Check existing positional and keyword call forms for this public Python function",
    )
    parser.add_argument(
        "--receipt-directory",
        type=Path,
        help="Private operator directory outside the actor mounts for this run",
    )
    args = parser.parse_args()
    if args.receipt_directory:
        args.receipt_directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    if args.tests != ".":
        normalized(args.tests)
    original = load_commit(args.repository, args.baseline)

    for target in args.preserve_public_call:
        public_signature(original, target)
    tested_trees = set()

    class Handler(socketserver.StreamRequestHandler):
        def handle(self):
            self.connection.settimeout(10)
            try:
                data = self.rfile.readline(MAX_REQUEST + 1)
                if len(data) > MAX_REQUEST or not data.endswith(b"\n"):
                    raise ValueError("Invalid request size")
                request = json.loads(data)
                if request.get("method") == "check_tree":
                    if (
                        request.get("baseline") != args.baseline
                        or request.get("tree") not in tested_trees
                    ):
                        raise ValueError(
                            "Publish the tested workspace with gitea_commit_workspace before opening this PR. The remote change has no passing receipt for this upstream base."
                        )
                    result = {"verified": True}
                else:
                    receipt = verify(request, original, args)
                    if args.receipt_directory:
                        path = args.receipt_directory / (
                            receipt["tested_tree"] + ".json"
                        )
                        temporary = path.with_suffix(".tmp")
                        temporary.write_text(
                            json.dumps({"baseline": args.baseline, "receipt": receipt})
                        )
                        temporary.replace(path)
                    tested_trees.add(receipt["tested_tree"])
                    result = {"receipt": receipt}
            except (
                ValueError,
                KeyError,
                TypeError,
                OSError,
                subprocess.SubprocessError,
            ) as exc:
                result = {"error": str(exc)[:1500]}
            self.wfile.write(json.dumps(result).encode() + b"\n")

    # Use a dedicated operator-owned directory accessible only to the gateway.
    with socketserver.UnixStreamServer(args.socket, Handler) as server:
        os.chmod(args.socket, 0o660)
        try:
            server.serve_forever()
        finally:
            Path(args.socket).unlink(missing_ok=True)


if __name__ == "__main__":
    main()
