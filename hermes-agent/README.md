# Connect Hermes to llama.cpp and Gitea

Start the [model server](../llama.cpp/README.md) first. This Compose project runs the Hermes gateway and the Gitea MCP server. You supply a Gitea instance reachable from Docker, a dedicated agent account and a checkout of a project that account can read. For contribution tests, let the account open upstream issues and PRs and write branches on its own fork. Use a disposable upstream for the first run.

## Set up a project and local state

Run these commands in `hermes-agent/` with Bash. Substitute your forge and project URL. The example keeps the Gitea token in the MCP container's environment. The local model accepts the placeholder key in the sample Hermes config.

```bash
export GITEA_HOST=https://git.example.org
export HERMES_UID="$(id -u)" HERMES_GID="$(id -g)"
read -rsp 'Gitea agent token: ' GITEA_ACCESS_TOKEN; echo
export GITEA_ACCESS_TOKEN

mkdir -p -m 700 state
test -e state/config.yaml || install -m 600 config.example.yaml state/config.yaml
git clone "$GITEA_HOST/owner/project.git" workspace
docker compose up -d --wait --wait-timeout 180
docker compose exec -T -u hermes -e HOME=/opt/data hermes hermes mcp test gitea
```

If you already have a clean checkout, export `HERMES_PROJECT_DIR` as its absolute path and skip the clone. Hermes can edit that directory. The Git remote identifies the upstream. The MCP token authenticates forge API calls separately from a host-side Git clone. You can also set the Compose variables using your stack manager. Keep `state/` local because it holds sessions and settings.

## Give Hermes a task

```bash
docker compose exec -T -u hermes -e HOME=/opt/data -w /workspace hermes \
  hermes chat --cli --oneshot --in /workspace -t terminal,file,mcp-gitea \
  --max-turns 60 -q 'Read the selected project and summarize what its tests cover.'
```

Use the [library repair prompts and grading procedure](../testing/README.md) for a write test. For a dependent request, add `--resume SESSION_ID` to the same command and pass the follow-up prompt. The model alias, endpoint and context are configured in `config.example.yaml`. The tested profile set `model.max_tokens` to 4,096. In a native gateway smoke test, generation exceeded a smaller value set in that field. For bounded tests, use the explicit wall-clock and turn limits in the grading procedure. The server separately sets its reasoning budget to 512 tokens.

## Differences from the scored profile

The published example exposes the upstream MCP server's native tools for repository discovery, issues, forks, branches and PRs. It has no host port for the token-bearing MCP endpoint. Check the discovered method list with `hermes mcp test gitea`. Hermes prefixes tool names with the configured server name.

The measured runs enabled terminal, file, skills, focused Gitea tools v0.1.11 and a workspace publisher v0.1.6. Those custom plugins tied a tested local diff to the personal fork, checked the upstream PR head and rendered an owner handoff with the exact commit and test totals. The example uses the public native integration. A local Git commit created by Hermes therefore still needs a publication mechanism, and a model's final text alone cannot establish that any PR contains its tested code. Use an independent clone of the actual review head to verify delivery. [Observed handoffs](../testing/results.md).

For comparison, the historical actor used the following CLI options with those plugins installed. The checkout and server hostname below use the public example’s paths.

```bash
hermes chat --cli --oneshot --in /workspace --format stream-json \
  --provider custom --base-url http://llama-cpp:8080/v1 --api-key local-only \
  --model Qwen3.6-27B.i1-IQ3_S.gguf \
  -t terminal,file,skills,gitea-focused,gitea-workspace --max-turns 60 \
  -q "$REQUEST"
```

Run `docker compose down` in this directory when finished. The selected checkout and Hermes state remain on disk.
