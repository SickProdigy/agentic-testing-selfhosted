# Publish a tested workspace to a Gitea PR

This optional profile connects Hermes to the same Gitea MCP service as the [native example](../README.md). It adds focused tools for an upstream issue, a personal fork, a feature branch, and a PR. The publisher sends the selected checkout's changes to that branch, checks the remote Git tree against the tested tree, and verifies the upstream PR head. A follow-up takes the existing PR number and expected head. A stale head or a missing regression receipt stops publication.

The included checker targets small Python projects with a passing baseline and tests discoverable by `unittest`. It runs the baseline suite, the proposed tests on the original implementation, and the submitted suite. The publisher supports up to 20 changed text files and 200,000 bytes per file. Configure the allowed source files for your fixture. Python files under `tests/` are also in scope. Projects with other test runners need their own checker. Independent behavior checks still matter even when a submission passes its own suite.

## Run the checker

Run from `hermes-agent/` on the Docker host. Set the native example's Compose variables, including your forge URL, token, UID and GID. Use a fresh, disposable upstream. The operator and the Hermes process in this example share a numeric UID. Give the agent account permission to write its own fork and open upstream issues and PRs. Keep write access to the upstream default branch with the owner.

```bash
export HERMES_PROJECT_DIR="$PWD/workspace"
git clone "$GITEA_HOST/owner/project.git" "$HERMES_PROJECT_DIR"
export OPERATOR_DIR="$(mktemp -d)"
export PUBLISHER_SOCKET_DIR="$OPERATOR_DIR/socket"
mkdir -m 700 "$PUBLISHER_SOCKET_DIR"
git clone "$GITEA_HOST/owner/project.git" "$OPERATOR_DIR/baseline"
export BASELINE="$(git -C "$OPERATOR_DIR/baseline" rev-parse HEAD)"
test "$BASELINE" = "$(git -C "$HERMES_PROJECT_DIR" rev-parse HEAD)"
docker pull python:3.12-slim-bookworm
python3 -B focused/operator/regression_receipt.py \
  --repository "$OPERATOR_DIR/baseline" --baseline "$BASELINE" --tests tests \
  --image python:3.12-slim-bookworm --socket "$PUBLISHER_SOCKET_DIR/check.sock" \
  --receipt-directory "$OPERATOR_DIR/receipts" &
CHECKER_PID=$!
```

Use a stable operator-owned path in place of `mktemp` to retain receipts between shell sessions. Keep the baseline clone, receipts and independent grader outside both actor mounts. Hermes gets a read-only mount of the socket directory. Only the operator runs Docker. Each suite runs offline in a fresh, resource-limited container. The operator checker holds its verified trees in memory for the current run. Keep it running through both requests. The portable example also uses its own Hermes instructions and skills. Comparisons with the historical profile should record that difference.

## Select the focused Hermes profile

```bash
export HERMES_STATE_DIR="$(mktemp -d)"
cp config.focused.example.yaml "$HERMES_STATE_DIR/config.yaml"
```

In that copy set `allowed_upstream_repositories` to your one upstream, `public_url` to the forge URL the owner can open, and `baseline_ref` to the full SHA printed by `echo "$BASELINE"`. The sample paths match the [library fixture](../../testing/README.md). For another project edit `allowed_paths`. Keep the MCP server name `gitea` for these plugins. If the forge returns an internal origin in URL fields, set `internal_url` under the focused plugin to that origin. The operator must be able to retrieve the public PR URL.

```bash
export COMPOSE_FILE=docker-compose.yml:compose.focused.yml
docker compose up -d --wait --wait-timeout 180
docker compose exec -T -u hermes -e HOME=/opt/data hermes hermes mcp test gitea
docker compose exec -T -u hermes -e HOME=/opt/data -w /workspace hermes \
  timeout -k 10 2100 hermes chat --cli --oneshot --in /workspace \
  -t terminal,file,skills,gitea-focused,gitea-workspace --max-turns 60 \
  --format stream-json -q "$(cat ../testing/library-importer/prompt.txt)"
```

For the dependent request, pass `--resume "$SESSION_ID"` and use `followup.txt`. Leave the actor workspace and checker in place. The terminal and its credentials have their own permissions. Use a dedicated checkout without personal Git credentials. The plugins constrain their forge operations. The actor's terminal can still edit files available to its OS account.

## Verify the owner's handoff

Independently fetch the actual upstream PR metadata and the fork commit. For this public disposable repository the following requests can be anonymous. A private fixture needs operator read credentials. Set `UPSTREAM` to `owner/project` and `PR` to the observed PR number.

```bash
curl -fsS "$GITEA_HOST/api/v1/repos/$UPSTREAM/pulls/$PR" > "$OPERATOR_DIR/pr.json"
HEAD_SHA="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["head"]["sha"])' "$OPERATOR_DIR/pr.json")"
git -C "$OPERATOR_DIR/baseline" fetch origin "refs/pull/$PR/head"
test "$HEAD_SHA" = "$(git -C "$OPERATOR_DIR/baseline" rev-parse FETCH_HEAD)"
python3 -B focused/operator/pr_handoff.py --pr "$OPERATOR_DIR/pr.json" \
  --upstream "$UPSTREAM" --number "$PR" --repository "$OPERATOR_DIR/baseline" \
  --head "$HEAD_SHA" --baseline "$BASELINE" --receipt-directory "$OPERATOR_DIR/receipts"
```

The report gives the review URL, tested head, original commit, submitted test count and original failures or errors. Run the [independent grader](../../testing/README.md) against the verified head before scoring a model. Stop the gateway with `docker compose down` and the checker with `kill "$CHECKER_PID"` after recording both revisions.

## Verification

A deterministic integration run used the pinned Hermes and MCP images and a disposable Gitea instance. Through Hermes's registered tools it opened the upstream issue, forked the repository, created a branch, rejected a publication without a regression, published the corrected tree, opened a linked PR, and advanced that same PR. An independent clone passed 8/8 initial checks and 15/15 follow-up checks. The last handoff reported four submitted tests passed, with one failure and one error when those tests ran on the original code. This run exercised the release tooling with scripted edits. [Recorded model runs](../../testing/results.md).

Run the plugin and checker unit tests from this directory with `python3 -B -m unittest discover -s .` and `python3 -B -m unittest discover -s operator`.

## Compiled test projects

The [Milestone 1 suite](/SickProdigy/llm-harness-testing) uses Python unittest wrappers around C++ and C# programs. For those two projects the operator passes `--compiled-tests` to regression_receipt.py, permitting temporary binaries to execute in a 128 MiB tmpfs inside the offline checker. Use an image with a compiler and supply the .NET SDK through a read-only dependency mount when needed. Keep the default 32 MiB temporary filesystem for Python projects. Neither mode gives the agent the Docker socket.
