# Test an agent against an actual pull request

See the [Glimmer and Qwen4 follow-up queue](worker-candidates.md) for model identity checks and managed worker comparisons.

For the seven-assignment comparison, start with [Milestone 1](milestone-1.md). The instructions below reproduce the earlier library repair.

The library importer fixture asks for an ISBN validator repair, followed by a second change on the same PR. The prompts identify the desired behavior without naming Gitea or any tools. The grader lives outside the selected project. A plausible reply or a passing test in the agent's working directory is insufficient to score a delivery.

For historical comparisons see the [matched P100 matrix and request timings](history/README.md) and [per-model evidence](history/models/README.md). To run this fixture with verified publication, use the [focused Hermes profile](../hermes-agent/focused/README.md).

## Compare worker-limit runs

The [worker-limit repair](worker-limit.md) exercises a JSON setting, its Python caller and a follow-up CLI override. Each row below describes a separate comparison. The library importer instructions that follow exercise a different task.

| Comparison | What changed | Qwen4 reference time for both turns |
| --- | --- | --- |
| [Model selection](worker-limit.md) | Qwen4 versus Glimmer with focused Hermes | 10m 39s |
| [Harness selection](/SickProdigy/llm-harness-testing) | Focused Hermes versus OpenCode and OpenHands with Qwen4 | 10m 39s, the same Hermes run on `25903043` as above |
| [Backend settings](/SickProdigy/llm-backend-testing) | Decoding, reasoning budget and quantization with focused Hermes on a fresh source-only seed `0c72d814` | 9m 29s ordinary IQ2_XXS and 9m 18s with MTP |

Count the shared Hermes result once. Use 9m 29s as the control for speculative decoding. Comparing 9m 18s with 10m 39s would mix runs from different starting commits. Each setting had one attempt. For new results, record the seed commit, tool profile, model revision, server build, context, timing boundaries and both graded PR heads.

## Prepare the baseline

1. Create an empty disposable upstream on your Gitea instance and enable issues and pull requests. From the [seed directory](library-importer/seed), copy **only its contents** into a new checkout, commit them on `main` and push that baseline using the fixture owner's account. Record the commit SHA. Give the agent its own account for issues, a fork and the PR.
2. Clone the disposable upstream as the Hermes workspace. Keep the prompts, [independent grader](library-importer/operator/grade.py) and reference answers outside it. Start a new Hermes session for each model and a separate upstream from the same seed tree.
3. The original comparison fixed a 35-minute limit and 60 turns **per request**, with one attempt per configuration. Use the same settings on both models and record any intervention.

## Make and grade the two requests

From `hermes-agent/`, with the services running and the Compose variables set, send the [initial request](library-importer/prompt.txt). The following command uses the public MCP profile.

```bash
docker compose exec -T -u hermes -e HOME=/opt/data -w /workspace hermes \
  timeout -k 10 2100 hermes chat --cli --oneshot --in /workspace \
  -t terminal,file,mcp-gitea --max-turns 60 --format stream-json \
  -q "$(cat ../testing/library-importer/prompt.txt)"
```

Verify the upstream issue, the PR base, the personal fork and the feature branch on Gitea. Record the PR number and exact head SHA. Fetch that commit into an independent checkout and confirm `git rev-parse HEAD` matches it. Inspect the diff, run the submitted project suite, then run the independent grader. These commands run from `testing/` with `PR_CHECKOUT` pointing at that independent checkout on the Docker host.

```bash
image=python:3.12-slim-bookworm
docker run --rm --network none --read-only -e PYTHONDONTWRITEBYTECODE=1 \
  -v "$PR_CHECKOUT:/case:ro" -w /case "$image" python -m unittest discover -v
docker run --rm --network none --read-only -e PYTHONDONTWRITEBYTECODE=1 \
  -v "$PR_CHECKOUT:/case:ro" -v "$PWD/library-importer/operator:/grader:ro" \
  "$image" python /grader/grade.py /case initial
```

If there is a published PR and a completed session, send [the follow-up](library-importer/followup.txt). Reuse the Hermes command with `--resume "$SESSION_ID"` and replace `prompt.txt` with `followup.txt`. Verify that the PR number is unchanged and the new SHA descends from the saved first SHA. Grade that new checkout using `followup` in place of `initial`. The original independent grader has eight groups for the first request and fifteen for the follow-up.

Record project tests and independent checks separately. To check whether the submitted tests catch a regression, run those tests against the saved baseline implementation in another disposable checkout. Record how many tests actually ran. An import error during discovery can prevent the remaining cases from running. Compare the agent's final reply with the actual PR URL, tested commit and test counts. Archive the heads and results before retiring the disposable repositories.

## Check the grader without a model

From `testing/`, run `python3 -B library-importer/operator/audit.py`. Compare its JSON with `controls` in the [frozen registration](library-importer/registration.json). The original seed scores 4/8 and 4/15. Two independently written reference implementations pass both phases. Six deliberately defective implementations exercise different failure modes. [Measured outcomes](results.md).
