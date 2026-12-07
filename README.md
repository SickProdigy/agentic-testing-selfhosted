# Agentic testing on self-hosted hardware

Can a local model take an ordinary coding request, fix the project, run its tests and leave a pull request you can review? On a single 16 GiB Tesla P100, stock Qwen3.6-27B IQ3_S with Hermes delivered three Python repairs and both requested updates to existing Gitea PRs. A separate JavaScript build exposed a limit worth checking before a merge. [Results, timings and model comparisons](testing/results.md).

## Run the two services

| Directory | What you run |
| --- | --- |
| [llama.cpp](llama.cpp/README.md) | Download the pinned 11.57 GiB GGUF and serve its OpenAI-compatible API with a 64K slot. |
| [hermes-agent](hermes-agent/README.md) | Point Hermes at that API, mount one project checkout and connect its Gitea MCP server to your own forge. |
| [testing](testing/README.md) | Run a two-request library repair, independently grade both PR heads and reproduce the grader controls. |

Start with llama.cpp, then bring up Hermes. Each directory has its own Docker Compose project. The two projects share a Docker network named `agentic-testing-inference`. Hermes reaches llama.cpp by service name. A separate network connects Hermes to the Gitea MCP service.

Use the [focused Gitea profile](hermes-agent/focused/README.md) to publish a tested checkout and verify the PR handoff. For the broader P100 comparison, see the [28-configuration pass/fail matrix](testing/history/README.md) and [individual model breakdowns](testing/history/models/README.md).

## Private model results

The downloadable stock Qwen model is the public baseline. You can run the same fixture and grader with your own model. When reporting a private fine-tune, use a stable run label and include the baseline, hardware, quantization, context, tool profile, elapsed time, and checks passed on the actual PR head. That lets readers repeat the method and compare outcomes using weights they have. SickGaming custom weights, adapters, checkpoints and training data stay private. [Stock and private adapter results](testing/results.md).
