# Model comparison index

[Top three and setup](README.md) · [Seven-project comparison](#seven-project-comparison) · [Longer projects](#longer-projects) · [Two-turn repairs](#multi-file-cli-repair) · [Original 28](#original-28-tested-configurations) · [Earlier experiments](#earlier-experiments)

Compare rows **within the same task**. Each table names its own test and model file. A pass on a short Python repair does not establish how a model would handle a multi-language project. If a model is absent from a table, we have no comparable result for that model there.

## Seven-project comparison

| Model file | Passed | Graded time | Peak VRAM | Host peak incl. cache |
| --- | ---: | ---: | ---: | ---: |
| [OpenUncensored Qwen4 35B A3B IQ2_M](https://huggingface.co/bartowski/OpenUncensored_Qwen4-35B-A3B-Uncensored-GGUF/blob/e5f9144f581c49e996fcd679039991ca77d894e1/OpenUncensored_Qwen4-35B-A3B-Uncensored-IQ2_M.gguf) | 7/7 | 57m 49s | 13,436 MiB | 10.28 GiB |
| [Glimmer 1.5 30B GSQ-RCO IQ3_XXS](https://huggingface.co/alesha-pro/Muse-Glimmer-1.5-30B-Uncensored-Strata/blob/c70ce50d73aa807db7d6bc582dacc2116dfd23db/gsq-rco-gguf/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS.gguf) | 7/7 | 80m 19s | 10,522 MiB | 10.92 GiB |
| [AtomicChat Glimmer 1.5 30B IQ3_XXS](https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF/blob/c4b679d3abdb77d18bfb3c8bab7cf8848471c458/Muse-Glimmer-1.5-30B-Uncensored-IQ3_XXS.gguf) | 7/7 | 86m 16s | 11,120 MiB | 10.28 GiB |
| Glimmer 1.5 30B UD-IQ3_XXS | 7/7 | 90m 36s | 12,840 MiB | 13.07 GiB |
| Qwen4 35B A3B UD-IQ2_XXS | 6/7 | 75m 52s | 11,654 MiB | 11.97 GiB |
| Codex GPT-5.6-Sol via Hermes-Codex | 7/7 | 21m 37s | Remote | Remote |

The first three rows are January’s runs. The last three are December’s. This table covers the seven assignments only. The [README](README.md#top-three-on-the-tesla-p100) includes five additional attempts per January build. Here we order local files by completed assignments and break ties by total graded time. The hosted row gives a reference on the same projects. December’s Glimmer also passed everything but took 4m 20s longer than AtomicChat. December’s Qwen4 missed the C++ overflow case. The January Qwen4 passed it. Their weights and quantizations both differ. See the [full December model history](testing/history/models/README.md) for earlier tests and excluded candidates.

The original [December prompts, results and C++ overflow](testing/milestone-1.md) and [January follow-up](testing/milestone-1-january.md) use the same seven projects. The [December evidence](testing/milestone-1.json) includes the hosted reference. Graded time excludes model loading and includes unsuccessful requests. A failed first PR can also leave fewer revisions to time.

## Longer projects

[January Glimmer results](testing/glimmer-milestones.md) · [Ten Glimmer audits](testing/glimmer-milestones.json) · [January Qwen4 results](testing/openq-milestones.md) · [Five Qwen4 audits](testing/openq-milestones.json)

### Billing accuracy and PR handoff

**GSQ-RCO was the only local build to deliver all three billing PRs.** OpenUncensored Qwen4 was fastest on average. AtomicChat’s second run coincided with heavy disk pressure and left a passing draft unpublished.

| Focused Hermes | Full workflow | Passing final PR | Mean elapsed | Peak GPU | Peak host RAM including cache | Rounding faults caught by published tests |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Muse Glimmer 1.5 30B GSQ-RCO IQ3_XXS | 3/3 | 3/3 | 31m 51s | 10,524 MiB | 8.56 GiB | 0/6 |
| AtomicChat Muse Glimmer 1.5 30B IQ3_XXS | 2/3 | 2/3 | 40m 01s | 11,120 MiB | 9.78 GiB | 2/4 |
| OpenUncensored Qwen4 35B A3B IQ2_M | 2/3 | 2/3 | 24m 36s | 13,436 MiB | 9.42 GiB | 1/4 |
| Muse Glimmer 1.5 30B UD-IQ3_XXS | 2/3 | 2/3 | 38m 39s | 12,840 MiB | 12.21 GiB | 0/4 |
| Qwen4-35B-A3B UD-IQ2_XXS | 1/3 | 2/3 | 37m 05s | 11,652 MiB | 11.82 GiB | 1/4 |
| Codex GPT-5.6-Sol | 3/3 | 3/3 | 7m 41s | N/A | N/A | 4/6 |

Means include timeouts. We tested two injected errors per passing final PR. Before the precision reminder, GSQ-RCO, UD Glimmer and Codex were exact on all three large orders. AtomicChat was exact once. Both Qwen4 builds were one cent high each time. [December timings and fault checks](testing/milestone-2-repeats.md) · [December request audits](testing/milestone-2-repeats.json)

### Extended billing deadline

We replayed the three billing cases that previously timed out. With a 30-minute final limit, all three standard-profile runs actually finished the final request in under 12 minutes. Two completed the full workflow. The third opened extra issues. With a test-writing instruction, only one of three completed the full workflow. One PR passed its own 22 tests while rounding a half-cent the wrong way.

**Keep independent checks and the 20-minute default.** These six selected attempts give us no evidence that the extra time rescued a handoff. [Read the paired comparison](testing/billing-deadline.md) · [Audit all six attempts](testing/billing-deadline.json)

### Scanner regression tests

**Eleven of twelve scanner attempts delivered a passing PR.** OpenUncensored Qwen4 finished fastest locally. GSQ-RCO, UD Glimmer and Codex caught all six faults twice. AtomicChat’s second attempt timed out with a passing local draft.

| Model | PRs passed | Run 1 | Run 2 | Mean | Faults caught per run | Peak GPU | Peak host RAM including cache |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Muse Glimmer 1.5 30B GSQ-RCO IQ3_XXS | 2/2 | 17m 49s | 15m 52s | 16m 50.5s | 6/6, 6/6 | 10,522 MiB | 7.29 GiB |
| AtomicChat Muse Glimmer 1.5 30B IQ3_XXS | 1/2 | 16m 29s | 20m 21s timeout | 18m 25s | 4/6, unpublished | 11,120 MiB | 10.11 GiB |
| OpenUncensored Qwen4 35B A3B IQ2_M | 2/2 | 9m 10s | 9m 13s | 9m 11.5s | 6/6, 3/6 | 13,436 MiB | 9.16 GiB |
| Muse Glimmer 1.5 30B UD-IQ3_XXS | 2/2 | 15m 29s | 18m 23s | 16m 56s | 6/6, 6/6 | 12,840 MiB | 12.29 GiB |
| Qwen4-35B-A3B UD-IQ2_XXS | 2/2 | 11m 03s | 9m 32s | 10m 17.5s | 2/6, 2/6 | 11,652 MiB | 11.96 GiB |
| Codex GPT-5.6-Sol | 2/2 | 3m 25s | 3m 33s | 3m 29s | 6/6, 6/6 | N/A | N/A |

In a separate event-order probe, OpenUncensored Qwen4 accepted both orders twice. GSQ-RCO, UD Qwen4 and UD Glimmer each produced one order-sensitive patch. [December trial details](testing/milestone-3.md) · [Six December audits](testing/milestone-3.json)

## Multi-file CLI repair

Qwen4 passed both requests on two distinct projects and finished fastest in both comparisons. Glimmer passed both projects too. In this second trial the CLI read a JSON setting but the worker ignored it. Each agent fixed that bug, added tests, opened an upstream issue and sent a fork PR. On the second turn each added a command-line override to the same PR. Both preserved the original Python caller and passed independent checks on the published commits.

| Model at 64K | Initial PR | Follow-up | Total graded time | Peak host RAM incl. load | Peak anonymous RAM sampled | Peak VRAM sampled |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Qwen4-35B-A3B UD-IQ2_XXS | Pass · 5m 35s | Pass · 5m 04s | 10m 39s | 12.01 GiB | 2.57 GiB | 11,652 MiB |
| Muse Glimmer 1.5 30B UD-IQ3_XXS | Pass · 11m 40s | Pass · 10m 06s | 21m 46s | 11.95 GiB | 1.20 GiB | 12,840 MiB |

Both stayed within the preferred 16 GiB host budget, including charged file cache, with a 24 GiB container ceiling. These times exclude model startup. The [seven-assignment comparison](testing/milestone-1.md) extends this work to more languages and a Codex reference. [Requests, independent checks and PR revisions](testing/worker-limit.md)

A separate [focused Hermes repeat](testing/worker-limit.md#backend-comparison) tested three Qwen4 quantizations on the same repair. All passed. IQ2_XXS used the least sampled VRAM and finished in 9m 29s with ordinary decoding. Built-in speculative decoding took 9m 18s. The IQ3_XXS and Q3_K_XL runs took 12m 47s and 16m 03s, respectively.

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

Qwen4 and Glimmer advanced to the multi-file CLI repair above. This trial used a focused Hermes tool profile, and the runs span different llama.cpp builds. The timings describe these setups on this task. Qwen3.6 remains the [documented setup](README.md#run-the-two-services) and passed three other Python repairs. [Earlier repairs and JavaScript results](testing/results.md) · [Historical 28-configuration matrix](testing/history/README.md)

## Short checks without a live forge

The [Qwen 4B probe](testing/worker-screen.md) and [larger-model probe](testing/large-worker-screen.md) used a 4,096-token slot and simulated file reads. Each file faced three versions of one arithmetic bug and four ways of asking a second question. A correct tool call alone earns no repair.

| File | Badge repairs | Van repairs |
| --- | ---: | ---: |
| Glimmer GSQ-RCO IQ3_XXS | 3/3 | 4/4 |
| AtomicChat Glimmer IQ3_XXS | 3/3 | 2/4 |
| OpenUncensored Qwen4 IQ2_M | 1/3 | 4/4 |
| Huihui Glimmer UD-IQ3_XXS | 0/3 | 1/4 |
| AtomicChat Glimmer IQ2_XXS | 0/3 | 0/4 |
| Qwen3 4B Q4_K_M | 0/3 | 0/4 |
| mlabonne Qwen3 4B abliterated Q4_K_M | 0/3 | 0/4 |
| Huihui Qwen3.5 4B abliterated Q4_K_M | 0/3 | 0/4 |
| Huihui Qwen3 4B Instruct 2507 abliterated Q4_K_M | 0/3 | 0/4 |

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

## Earlier experiments

The [model history](testing/history/models/README.md) collects the source and evidence for each family. The entries below include partial trials, training references and hardware exclusions. Research-only suggestions stay in the history index.

| Model | Role in this setup |
| --- | --- |
| [DeepHermes 3 Llama 8B](testing/history/models/deephermes3-llama8b.md) | Historical template failure |
| [DeepHermes 3 Mistral 24B Preview](testing/history/models/deephermes3-mistral24b.md) | Historical context exclusion |
| [DeepSeek V4 Flash MTP auxiliary file](testing/history/models/deepseek-v4-flash-mtp.md) | Auxiliary artifact only |
| [Devstral Small 2 24B Instruct 2512](testing/history/models/devstral-small2-24b.md) | Historical wider-memory comparison |
| [Empero Qwable 9B Claude Fable 5](testing/history/models/qwable-9b.md) | Retired comparison |
| [GLM-4.7-Flash](testing/history/models/glm47-flash.md) | Historical offload comparison |
| [Hermes 2 Pro Mistral 7B](testing/history/models/hermes2-pro-mistral7b.md) | Historical tool and context failure |
| [Hermes 3 Llama 3.1 8B](testing/history/models/hermes3-llama31-8b.md) | Historical routing failure |
| [Hermes 4 14B](testing/history/models/hermes4-14b.md) | Historical issue-write failure |
| [LiquidAI LFM2.5-8B-A1B](testing/history/models/lfm25-8b-a1b.md) | Retired as main agent |
| [Meta Llama 3.1 8B Instruct](testing/history/models/llama31-8b-instruct.md) | Historical tool failure |
| [Ministral 3 14B Instruct 2512](testing/history/models/ministral14-instruct.md) | Historical size comparison |
| [NousCoder 14B](testing/history/models/nouscoder14b.md) | Historical issue-write failure |
| [Parable Qwen3 8B Claude Fable 5](testing/history/models/parable-8b.md) | Context exclusion |
| [Qwen2.5 Coder 14B Instruct](testing/history/models/qwen25-coder14b.md) | Historical tool failure |
| [Qwen2.5 Coder 7B Instruct](testing/history/models/qwen25-coder7b.md) | Historical tool failure |
| [Qwen3 14B](testing/history/models/qwen3-14b.md) | Historical context and schema failure |
| [Qwen3.5 14B A3B Claude Opus Reasoning Distilled 4.6](testing/history/models/qwen35-opus-distilled.md) | Retired mixed candidate |
| [Qwen3.5-4B](testing/history/models/qwen35-4b.md) | Small official training reference |
| [Qwen3.5-4B fixed-step 16 adapter](testing/history/models/qwen35-4b-step16.md) | Training comparison |
| [Qwen3.5-4B two-update adapter](testing/history/models/qwen35-4b-adapter.md) | Training comparison |
| [Qwen3.6-35B-A3B](testing/history/models/qwen36-35b-a3b.md) | Larger-model comparison |
