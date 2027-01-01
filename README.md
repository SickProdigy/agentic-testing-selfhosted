# Self-hosted coding agent trials

The goal is a self-hosted coding agent I can work with the way I use Codex or Claude. I want to describe a feature or bug once, leave the agent working, and come back to a change I can review. It should find its way around the repository, choose the right tools, fix problems it discovers while testing, and carry a follow-up request through to the same pull request without needing each step spelled out.

We give each agent a disposable Gitea project and independently test the commits it publishes. Local models run through Hermes and llama.cpp on one 16 GiB Tesla P100. Hermes-Codex ran the same assignments using OpenAI’s GPT-5.6-Sol. **N/A** in the memory columns means Codex ran inference remotely. We measured only the local llama.cpp servers.

Future Codex comparisons will use GPT-6.2-Sol and report its results separately.

[Glimmer 30B and Qwen4 35B comparison](testing/large-worker-screen.md) · Gitea routing, Python repairs and GPU placement

[Qwen 4B community model checks](testing/worker-screen.md) · Simulated forge selection and Python repairs on the P100

[Upcoming Glimmer and Qwen4 trials](testing/worker-candidates.md) · Model identity checks and managed worker comparisons

## Latest trial · Can more time improve PR delivery?

We replayed the three billing cases that previously timed out. With a 30-minute final limit, all three standard-profile runs actually finished the final request in under 12 minutes. Two completed the full workflow. The third opened extra issues. With a test-writing instruction, only one of three completed the full workflow. One PR passed its own 22 tests while rounding a half-cent the wrong way.

**Keep independent checks and the 20-minute default.** These six selected attempts give us no evidence that the extra time rescued a handoff. [Read the paired comparison](testing/billing-deadline.md) · [Audit all six attempts](testing/billing-deadline.json)

## Milestone 3 · Two fresh runs per model

**All six scanner repairs passed.** Qwen4 was faster locally. Glimmer's tests caught all six deliberately introduced replay errors in both runs. We tested each PR on separate copies to measure what its tests would catch later.

| Model | PRs passed | Run 1 | Run 2 | Mean | Faults caught per run | Peak GPU | Peak host RAM including cache |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Muse Glimmer 1.5 30B UD-IQ3_XXS | 2/2 | 15m 29s | 18m 23s | 16m 56s | 6/6, 6/6 | 12,840 MiB | 12.29 GiB |
| Qwen4-35B-A3B UD-IQ2_XXS | 2/2 | 11m 03s | 9m 32s | 10m 17.5s | 2/6, 2/6 | 11,652 MiB | 11.96 GiB |
| Codex GPT-5.6-Sol | 2/2 | 3m 25s | 3m 33s | 3m 29s | 6/6, 6/6 | N/A | N/A |

The test-quality lead changed from the billing trial below. Each local model also produced one patch sensitive to delivery order at an integer boundary. [Trial details and tradeoffs](testing/milestone-3.md) · [All six audits](testing/milestone-3.json)

## Milestone 2 · Three billing attempts per model

**Both local models published passing final code twice.** Glimmer completed the full handoff twice and Qwen4 once. All three local timeouts came on the final request.

| Focused Hermes | Full workflow | Passing final PR | Mean elapsed | Peak GPU | Peak host RAM including cache | Rounding faults caught by published tests |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Muse Glimmer 1.5 30B UD-IQ3_XXS | 2/3 | 2/3 | 38m 39s | 12,840 MiB | 12.21 GiB | 0/4 |
| Qwen4-35B-A3B UD-IQ2_XXS | 1/3 | 2/3 | 37m 05s | 11,652 MiB | 11.82 GiB | 1/4 |
| Codex GPT-5.6-Sol | 3/3 | 3/3 | 7m 41s | N/A | N/A | 4/6 |

Means include timeouts. We tested two injected errors per published final version. Before the precision reminder, Glimmer and Codex were exact on all three large orders. Qwen4 was one cent high each time. [Individual timings, drafts and fault checks](testing/milestone-2-repeats.md) · [All 27 request audits](testing/milestone-2-repeats.json)

## Milestone 1 · Seven development assignments

**Muse Glimmer 1.5 30B passed 7/7 assignments on a single 16 GiB P100. Qwen4 passed 6/7.** The Codex reference also passed 7/7. That result led us to test Glimmer alongside Qwen4 in Milestone 2. Qwen4 finished the Python CLI, JavaScript repair and combined feature request faster than Glimmer.

| Focused Hermes 1.0.8 | Passed | Total graded time | Sampled peak VRAM | Peak host RAM |
| --- | ---: | ---: | ---: | ---: |
| Muse Glimmer 1.5 30B UD-IQ3_XXS | 7/7 | 90m 36s | 12,840 MiB | 13.07 GiB |
| Qwen4-35B-A3B UD-IQ2_XXS | 6/7 | 75m 52s | 11,654 MiB | 11.97 GiB |
| Codex GPT-5.6-Sol | 7/7 | 21m 37s | N/A | N/A |

Times sum all ten requests per model, including the C++ miss. Host RAM is the llama.cpp container peak including charged cache and model loading. See [backend testing](/SickProdigy/llm-backend-testing) for sampling details. One run per assignment gives us a shortlist. It cannot establish parity with Codex in an editor or predict reliability on a large project.

[See all seven tasks, the four-turn PR and the C++ failure](testing/milestone-1.md) · [Per-commit evidence](testing/milestone-1.json) · [Original 28 configurations](#original-28-tested-configurations) · [Model history](testing/history/models/README.md)

The [Compose walkthrough](#run-the-two-services) still uses the earlier Qwen3.6-27B IQ3_S baseline. The milestone uses different weights and server settings.

## Find the right experiment

| What you want to compare | Where to start | What to look for |
| --- | --- | --- |
| Models on the same task | [Batching repair](testing/publish-batches.md) and [worker configuration](testing/worker-limit.md) | Which published fixes survived a change in requirements? |
| Agents using the same model | [llm-harness-testing](/SickProdigy/llm-harness-testing) → `results.md` | Hermes and OpenCode delivered both revisions. OpenHands passed locally but never delivered a PR. |
| Serving speed and memory | [llm-backend-testing](/SickProdigy/llm-backend-testing) → `p100.md` | Compare quantization, CPU placement, speculative decoding and actual context used. |
| Stock versus fine-tuned models | [llm-training-testing](/SickProdigy/llm-training-testing) | Compare the held-out PR results before trying the synthetic training pipeline. |

The worker-limit task appears in three projects. The [trial guide](testing/README.md#compare-worker-limit-runs) explains which timings belong together.

## Multi-file CLI repair

Qwen4 passed both requests on two distinct projects and finished fastest in both comparisons. Glimmer passed both projects too. In this second trial the CLI read a JSON setting but the worker ignored it. Each agent fixed that bug, added tests, opened an upstream issue and sent a fork PR. On the second turn each added a command-line override to the same PR. Both preserved the original Python caller and passed independent checks on the published commits.

| Model at 64K | Initial PR | Follow-up | Total graded time | Peak host RAM incl. load | Peak anonymous RAM sampled | Peak VRAM sampled |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Qwen4-35B-A3B UD-IQ2_XXS | Pass · 5m 35s | Pass · 5m 04s | 10m 39s | 12.01 GiB | 2.57 GiB | 11,652 MiB |
| Muse Glimmer 1.5 30B UD-IQ3_XXS | Pass · 11m 40s | Pass · 10m 06s | 21m 46s | 11.95 GiB | 1.20 GiB | 12,840 MiB |

Both stayed within the preferred 16 GiB host budget, including charged file cache, with a 24 GiB container ceiling. These times exclude model startup. The [seven-assignment comparison](testing/milestone-1.md) extends this work to more languages and a Codex reference. [Requests, independent checks and PR revisions](testing/worker-limit.md)

A later [focused Hermes repeat](testing/worker-limit.md#backend-comparison) tested three Qwen4 quantizations on the same repair. All passed. IQ2_XXS used the least sampled VRAM and finished in 9m 29s with ordinary decoding. Built-in speculative decoding took 9m 18s.

## Results from the two-turn coding trial

**Qwen4-35B-A3B, Muse Glimmer 1.5 and Qwen3.8 passed both requests. Qwen4 finished fastest at 11m 20s.** Each model had one attempt on the same Python batching bug with a 65,536-token context window. Times cover both requests through grading and exclude model startup.

| Model and quantization | Repair checks on PR | Follow-up checks on same PR | Time | Peak sampled system RAM | Peak anonymous RAM |
| --- | ---: | ---: | ---: | ---: | ---: |
| Qwen4-35B-A3B · UD-IQ2_XXS | 3/3 | 7/7 | 11m 20s | 5.13 GiB | 2.82 GiB |
| Muse Glimmer 1.5 30B · UD-IQ3_XXS | 3/3 | 7/7 | 15m 20s | 5.34 GiB | 1.28 GiB |
| Qwen3.8-27B · IQ3_S | 3/3 | 7/7 | 29m 03s | 9.65 GiB | 5.21 GiB |
| Qwen3.6-27B · IQ3_S | 0/3 | 2/7 | 29m 41s | 5.16 GiB | 4.50 GiB |

**Qwen4 used the P100 and system RAM.** Its two GGUF shards total 21.8 GiB on disk. With a 65,536-token slot, GPU memory use at readiness was 11,576 MiB. The run log also shows an attention operation assigned to the CPU. The system RAM column shows the highest llama.cpp container memory observed during the two graded requests (cAdvisor samples about every 15 seconds, including charged file cache). Peak anonymous RAM is the highest sampled container RSS over the same window. The two peaks can occur at different times. File-backed model pages can count as cache even while the CPU uses them. Neither column measures the exact amount of offloaded weights. Startup and other containers are excluded. All four trials recorded zero container swap. Qwen4 activates about 3B parameters per token in its 35B mixture-of-experts model, which helps explain how a model larger than VRAM can still generate quickly. The 11m 20s includes both rounds of editing, testing and PR handoff. [Qwen4 architecture](https://huggingface.co/Qwen/Qwen4-35B-A3B#model-overview)

The bug merged records for the same destination even when another destination came between them. The first request was to preserve those boundaries and input order. The follow-up added a batch-size limit. All four agents opened a linked fork PR and updated it. Qwen3.6 changed the public function’s return type and adjusted the tests to accept it. Its submitted tests passed both times, but independent checks caught the broken contract. [Read the requests, grading procedure and commit-level results](testing/publish-batches.md).

**What to take away:** Qwen4 and Glimmer advanced to the multi-file CLI repair above. This trial used a focused Hermes tool profile, and the runs span different llama.cpp builds. The timings describe these setups on this task. Qwen3.6 remains the documented setup below and passed three other Python repairs. [Earlier repairs and JavaScript results](testing/results.md) · [Historical 28-configuration matrix](testing/history/README.md)

## Original 28 tested configurations

The December 5 Hermes comparison covered 89 sessions and 110 requests on the same 16 GiB P100. **12 of 28 configurations delivered working changes on all three core tasks.** None met the repeatability requirement for unattended use. Select a model name for its earlier results and exact artifact.

A **strict pass** includes a working published change and the required verification and handoff. **Working PR, strict miss** means the change landed correctly but missed a stricter requirement. Runs marked *coverage only* took place after repeatability scoring stopped for that model.

| Model and quantization | Cache expiry repair | Same-PR change | Recovery after a publication error |
| --- | --- | --- | --- |
| [Qwen3.6-27B.i1-IQ3_S](testing/history/models/qwen36-27b.md) | Strict pass | Strict pass | Working PR, strict miss |
| [Qwen3.5-9B-SWE-GRPO-Q5_K_M](testing/history/models/swe-grpo-9b.md) | Working PR, strict miss | Working PR, strict miss | Strict pass (coverage only) |
| [MindForge-27B-IQ3_S](testing/history/models/mindforge-27b.md) | Working PR, strict miss | Working PR, strict miss | Working PR, strict miss (coverage only) |
| [gemma-4-12b-it-Q6_K](testing/history/models/gemma4-12b.md) | Working PR, strict miss | Working PR, strict miss | Working PR, strict miss (coverage only) |
| [Qwen3.5-9B-Q5_K_M](testing/history/models/qwen35-9b.md) | Strict pass | Fail | Strict pass (coverage only) |
| [Qwen3.6-14B-A3B-VibeForged-v2-Q4_K_M](testing/history/models/vibeforged-v2.md) | Fail | Working PR, strict miss | Fail (coverage only) |
| [gpt-oss-20b-MXFP4](testing/history/models/gpt-oss-20b.md) | Fail | Fail | Working PR, strict miss (coverage only) |
| [gemma-4-E4B-it-Q5_K_M](testing/history/models/gemma4-e4b.md) | Fail | Fail | Fail (coverage only) |
| [Qwen3.6-14B-A3B-FableVibes-Q4_K_M](testing/history/models/fablevibes.md) | Working PR, strict miss | Fail (coverage only) | Fail (coverage only) |
| [Ministral-3-8B-Instruct-2512-Q5_K_M](testing/history/models/ministral8-instruct.md) | Fail | Fail | Fail (coverage only) |
| [granite-4.2-8b-Q6_K](testing/history/models/granite42-8b.md) | Working PR, strict miss | Fail | Fail (coverage only) |
| [Ornith-1.5-9B-Q6_K](testing/history/models/ornith15-9b.md) | Strict pass | Strict pass | Working PR, strict miss |
| [Nemotron-3.5-Bolt-E4B-Q4_K_M](testing/history/models/bolt-e4b.md) | Fail | Fail | Fail (coverage only) |
| [MiMo-V2.6-Distill-Qwen-9B-Q6_K](testing/history/models/mimo-distill-9b.md) | Strict pass | Working PR, strict miss | Working PR, strict miss |
| [Mellum2.1-12B-A2.5B-Instruct-Q6_K](testing/history/models/mellum21-instruct.md) | Fail | Fail (coverage only) | Fail (coverage only) |
| [Mellum2.1-12B-A2.5B-Thinking-Q6_K](testing/history/models/mellum21-thinking.md) | Strict pass | Working PR, strict miss | Working PR, strict miss (coverage only) |
| [nvidia_NVIDIA-Nemotron-Nano-9B-v2-Q5_K_M](testing/history/models/nemotron-nano9b-v2.md) | Fail | Fail | Fail (coverage only) |
| [Qwen3.8-9B-Q5_K_M](testing/history/models/empero-qwen38-9b.md) | Working PR, strict miss | Fail (coverage only) | Working PR, strict miss (coverage only) |
| [Ministral-3-8B-Reasoning-2512-Q5_K_M](testing/history/models/ministral8-reasoning.md) | Fail | Fail (coverage only) | Fail (coverage only) |
| [FlashModel-Qwen3.5-9B-Q5_K_M](testing/history/models/flashmodel-9b.md) | Working PR, strict miss | Working PR, strict miss | Strict pass (coverage only) |
| [Qwen3.5-9B-Agent.q5_k_m](testing/history/models/qwen35-agent.md) | Strict pass | Working PR, strict miss | Working PR, strict miss |
| [Qwen3.5-9B-9b-v5s1-imat-Q4_K_M](testing/history/models/qwen35-toolcall-preview.md) | Strict pass | Fail | Working PR, strict miss (coverage only) |
| [Ornith-1.5-9B-uncensored.Q5_K_M](testing/history/models/ornith15-uncensored.md) | Working PR, strict miss | Working PR, strict miss | Working PR, strict miss (coverage only) |
| [Qwopus3.5-4B-Coder-Fable5-v1-Q5_K_M](testing/history/models/qwopus-fable5-4b.md) | Working PR, strict miss | Fail (coverage only) | Fail (coverage only) |
| [Qwen3.6-14B-A3B-VibeForged-v2-Q6_K](testing/history/models/vibeforged-v2.md) | Strict pass | Fail | Working PR, strict miss (coverage only) |
| [Qwen3.6-14B-A3B-FableVibes-Q6_K](testing/history/models/fablevibes.md) | Working PR, strict miss | Fail (coverage only) | Working PR, strict miss (coverage only) |
| [Qwen3.8-27B-hermes-IQ3_XXS](testing/history/models/adapted-qwen38-27b.md) | Strict pass | Strict pass | Working PR, strict miss |
| [Qwen3.8-27B-hermes-Q4_K_M](testing/history/models/adapted-qwen38-27b.md) | Strict pass | Working PR, strict miss | Strict pass (coverage only) |

[Original matrix with repeatability decisions and timings](testing/history/README.md) · [All 110 request records (CSV)](testing/history/sessions.csv) · [Earlier models, guided trials and research candidates](testing/history/models/README.md)

## Run the two services

| Directory | What you run |
| --- | --- |
| [llama.cpp](llama.cpp/README.md) | Download the pinned 11.57 GiB Qwen3.6-27B IQ3_S GGUF and serve its OpenAI-compatible API with a 64K slot. |
| [hermes-agent](hermes-agent/README.md) | Point Hermes at that API, mount one project checkout and connect its Gitea MCP server to your own forge. |
| [testing](testing/README.md) | Run a two-request library repair, independently grade both PR heads and reproduce the grader controls. |

Start with llama.cpp, then bring up Hermes. Each directory has its own Docker Compose project. The two projects share a Docker network named `agentic-testing-inference`. Hermes reaches llama.cpp by service name. A separate network connects Hermes to the Gitea MCP service.

Use the [focused Gitea profile](hermes-agent/focused/README.md) to publish a tested checkout and verify the PR handoff. For the broader P100 comparison, see the [28-configuration pass/fail matrix](testing/history/README.md) and [individual model breakdowns](testing/history/models/README.md).

## Private model results

The downloadable stock Qwen model is the public baseline. You can run the same fixture and grader with your own model. When reporting a private fine-tune, use a stable run label and include the baseline, hardware, quantization, context, tool profile, elapsed time, and checks passed on the actual PR head. That lets readers repeat the method and compare outcomes using weights they have. SickGaming custom weights, adapters, checkpoints and training data stay private. [Stock and private adapter results](testing/results.md).

## License

This project's original code and documentation are available under the [MIT License](LICENSE). Third-party models, datasets and tools retain their own licenses.
