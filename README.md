# Self-hosted coding agent trials

The goal is a self-hosted coding agent I can work with the way I use Codex or Claude. I want to describe a feature or bug once, leave the agent working, and come back to a change I can review. It should find its way around the repository, choose the right tools, fix problems it discovers while testing, and carry a follow-up request through to the same pull request without needing each step spelled out.

We test that workflow with Hermes Agent and models served by llama.cpp on a single 16 GiB Tesla P100. In the trial below, each agent gets a project checkout, a bug report and access to a disposable Gitea forge. We grade two commits independently: the fix it publishes from its fork and the update it makes when the requirements change.

## Results from the two-turn coding trial

**Qwen4-35B-A3B, Muse Glimmer 1.5 and Qwen3.8 passed both requests. Qwen4 finished fastest at 11m 20s.** Each model had one attempt on the same Python batching bug with a 65,536-token context window. Times cover both requests through grading and exclude model startup.

| Model and quantization | Repair checks on PR | Follow-up checks on same PR | Time |
| --- | ---: | ---: | ---: |
| Qwen4-35B-A3B · UD-IQ2_XXS | 3/3 | 7/7 | 11m 20s |
| Muse Glimmer 1.5 30B · UD-IQ3_XXS | 3/3 | 7/7 | 15m 20s |
| Qwen3.8-27B · IQ3_S | 3/3 | 7/7 | 29m 03s |
| Qwen3.6-27B · IQ3_S | 0/3 | 2/7 | 29m 41s |

The bug merged records for the same destination even when another destination came between them. The first request was to preserve those boundaries and input order. The follow-up added a batch-size limit. All four agents opened a linked fork PR and updated it. Qwen3.6 changed the public function’s return type and adjusted the tests to accept it. Its submitted tests passed both times, but independent checks caught the broken contract. [Read the requests, grading procedure and commit-level results](testing/publish-batches.md).

**What to take away:** Qwen4 and Glimmer are the first two we’d compare on a fresh multi-file repair. This trial used a focused Hermes tool profile, and the runs span different llama.cpp builds. The timings describe these setups on this task. Qwen3.6 remains the documented setup below and passed three other Python repairs. [Earlier repairs and JavaScript results](testing/results.md) · [Historical 28-configuration matrix](testing/history/README.md)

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
