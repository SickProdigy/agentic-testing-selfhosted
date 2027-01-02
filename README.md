# Self-hosted coding agents on a 16 GiB GPU

We give Hermes a coding request and a fresh Gitea repository. A pass means we can open the pull request, fetch the exact commit and verify that it works. The goal is to describe a change once, leave the agent working and come back to code ready for review.

**[Compare all tested models](MODELS.md)** · [Seven assignments and timings](testing/milestone-1-january.md) · [Per-commit evidence](testing/milestone-1-january.json) · [Run the two services](#run-the-two-services)

## Top three on the Tesla P100

**GSQ-RCO Glimmer delivered all 12 PRs. OpenUncensored Qwen4 was faster.** For unattended work we’d start with GSQ-RCO. For quick iteration with a reviewer available, Qwen4 finished five of the first seven assignments fastest and had the lowest local mean on both longer projects.

| Model and GGUF | PRs delivered | Seven assignments | Billing | Scanner | Peak VRAM | Peak host RAM |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **1. Muse Glimmer 1.5 30B GSQ-RCO IQ3_XXS** | 12/12 | 80m 19s | 3/3 | 2/2 | 10.28 GiB | 10.92 GiB |
| **2. OpenUncensored Qwen4 35B A3B IQ2_M** | 11/12 | 57m 49s | 2/3 | 2/2 | 13.12 GiB | 10.28 GiB |
| **3. AtomicChat Muse Glimmer 1.5 30B IQ3_XXS** | 10/12 | 86m 16s | 2/3 | 1/2 | 10.86 GiB | 10.28 GiB |

All three passed the first seven assignments once. We rank these January builds by complete workflows across those seven plus three billing attempts and two scanner attempts. That’s nine distinct projects. The time column covers only the first seven. [All ten Glimmer attempts](testing/glimmer-milestones.md) · [All five Qwen4 attempts](testing/openq-milestones.md)

January 1–2, 2027 · Focused Hermes 1.0.8 · llama.cpp b13449 · 65,536-token context. We sampled VRAM about every 15 seconds. Host peaks include charged file cache. Qwen4’s 23.77 GiB file ran across GPU and CPU. GSQ-RCO ran without Strata steering. Times exclude model loading.

[Exact model downloads and all five local results](MODELS.md#seven-project-comparison) · [December Codex reference](testing/milestone-1.md) · [Original 28 configurations](MODELS.md#original-28-tested-configurations)

## What a pass means

The agent had to open an upstream issue, work on a fork, add a regression test, publish a linked PR and return the review URL. We ran the submitted tests and independent checks against the published code. For example, an earlier Qwen4 build passed its own ten C++ tests but returned **−1** for an interval lasting **4,294,967,295** units. The January build passed that boundary check.

## Longer projects

GSQ-RCO averaged **31m 51s on billing** and **16m 51s on scanner repairs**. It calculated the large order correctly before the precision reminder every time. Its tests caught 12/12 scanner faults but missed all six rounding errors we injected into copies of its billing PRs. Keep independent money checks even when the agent’s tests pass.

OpenUncensored Qwen4 averaged **24m 36s** and **9m 12s** respectively. One PR charged $4.99 for free shipping. AtomicChat left two working drafts unpublished. Both count as missed deliveries.

[Compare timings, memory and fault detection](MODELS.md#longer-projects) · [Review the ten Glimmer audits](testing/glimmer-milestones.json)

## Run the two services

1. [Serve the model with llama.cpp](llama.cpp/README.md). The Compose example uses the earlier Qwen3.6 27B baseline. For the top three, use the [January model files and server settings](testing/milestone-1-january.md#repeat-the-comparison).
2. [Connect Hermes](hermes-agent/README.md) to the API and your Gitea instance. The [focused profile](hermes-agent/focused/README.md) provides the publication tools used here.
3. [Try a two-request repair](testing/README.md) or run the [seven-project suite](https://github.com/SickProdigy/llm-harness-testing/tree/main/fixtures/milestone) on disposable projects.

[Harness comparisons](https://github.com/SickProdigy/llm-harness-testing) · [Backend and memory tests](https://github.com/SickProdigy/llm-backend-testing) · [Training experiments](https://github.com/SickProdigy/llm-training-testing) · [Stock and private adapter results](testing/results.md)

## License

[MIT](LICENSE) covers our original code and documentation. Third-party models, datasets and tools retain their own licenses.
