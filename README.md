# Self-hosted coding agents on a 16 GiB GPU

We give Hermes a coding request and a fresh Gitea repository. A pass means we can open the pull request, fetch the exact commit and verify that it works. The goal is to describe a change once, leave the agent working and come back to code ready for review.

**[Compare all tested models](MODELS.md)** · [Seven assignments and timings](testing/milestone-1-january.md) · [Per-commit evidence](testing/milestone-1-january.json) · [Run the two services](#run-the-two-services)

## Top three on the Tesla P100

**OpenUncensored Qwen4 finished five of seven assignments fastest.** It took 7m 42s to repair a roster tool and handle three more requests on the same PR. Both Glimmer builds took over 20 minutes. For C#, GSQ-RCO Glimmer finished almost six minutes ahead of Qwen4.

| Model and GGUF | Passed | Total time | Peak VRAM | Peak host RAM |
| --- | ---: | ---: | ---: | ---: |
| **1. OpenUncensored Qwen4 35B A3B IQ2_M** | 7/7 | 57m 49s | 13.12 GiB | 10.28 GiB |
| **2. Muse Glimmer 1.5 30B GSQ-RCO IQ3_XXS** | 7/7 | 80m 19s | 10.28 GiB | 10.92 GiB |
| **3. AtomicChat Muse Glimmer 1.5 30B IQ3_XXS** | 7/7 | 86m 16s | 10.86 GiB | 10.28 GiB |

- **For speed**, start with Qwen4 if you have spare system RAM. Its 23.77 GiB file ran across the GPU and CPU.
- **For less GPU memory use**, choose GSQ-RCO Glimmer. It also finished the Docker service and C# assignments fastest. We used standard llama.cpp without Strata steering.
- **For a smaller download**, AtomicChat’s 10.38 GiB file passed every assignment, including the full PR revision sequence.

January 1, 2027 · Focused Hermes 1.0.8 · llama.cpp b13449 · 65,536-token context. We order local models by passes, then total graded time. VRAM was sampled about every 15 seconds. Host RAM includes charged file cache. Times exclude model loading. Each file had one attempt per project, so differences in timing need repeat runs.

[Exact model downloads and all five local results](MODELS.md#seven-project-comparison) · [December Codex reference](testing/milestone-1.md) · [Original 28 configurations](MODELS.md#original-28-tested-configurations)

## What a pass means

The agent had to open an upstream issue, work on a fork, add a regression test, publish a linked PR and return the review URL. We ran the submitted tests and independent checks against the published code. For example, an earlier Qwen4 build passed its own ten C++ tests but returned **−1** for an interval lasting **4,294,967,295** units. The January build passed that boundary check.

## Longer projects

**OpenUncensored Qwen4 delivered 2/3 billing changes and 2/2 scanner repairs.** It averaged 24m 36s on billing and 9m 11.5s on scanner work, fastest locally on both. One billing PR charged $4.99 for free shipping even though its own tests passed. Its final revision never reached the PR.

For scanner test coverage, the earlier UD Glimmer build caught 12/12 injected faults across two attempts. OpenUncensored Qwen4 caught 9/12. The two Glimmer files in the top three still need these longer trials.

[Compare longer projects side by side](MODELS.md#longer-projects) · [Five Qwen4 attempts and failure details](testing/openq-milestones.md)

## Run the two services

1. [Serve the model with llama.cpp](llama.cpp/README.md). The Compose example uses the earlier Qwen3.6 27B baseline. For the top three, use the [January model files and server settings](testing/milestone-1-january.md#repeat-the-comparison).
2. [Connect Hermes](hermes-agent/README.md) to the API and your Gitea instance. The [focused profile](hermes-agent/focused/README.md) provides the publication tools used here.
3. [Try a two-request repair](testing/README.md) or run the [seven-project suite](https://github.com/SickProdigy/llm-harness-testing/tree/main/fixtures/milestone) on disposable projects.

[Harness comparisons](https://github.com/SickProdigy/llm-harness-testing) · [Backend and memory tests](https://github.com/SickProdigy/llm-backend-testing) · [Training experiments](https://github.com/SickProdigy/llm-training-testing) · [Stock and private adapter results](testing/results.md)

## License

[MIT](LICENSE) covers our original code and documentation. Third-party models, datasets and tools retain their own licenses.
