# Milestone 1 · Autonomous software development

December 22, 2026 · [January follow-up with three more GGUFs](milestone-1-january.md)

**Muse Glimmer 1.5 30B passed 7/7 assignments on a single 16 GiB P100. Qwen4 passed 6/7.** The Codex reference also passed 7/7. Glimmer is our first choice for the next mixed-language trial. Qwen4 finished the Python CLI, JavaScript repair and combined feature request faster than Glimmer.

| Focused Hermes 1.0.8 | Passed | Total graded time | Sampled peak VRAM | Peak host RAM |
| --- | ---: | ---: | ---: | ---: |
| Muse Glimmer 1.5 30B UD-IQ3_XXS | 7/7 | 90m 36s | 12,840 MiB | 13.07 GiB |
| Qwen4-35B-A3B UD-IQ2_XXS | 6/7 | 75m 52s | 11,654 MiB | 11.97 GiB |
| Codex GPT-5.6-Sol | 7/7 | 21m 37s | N/A | N/A |

Times sum all ten requests per model, including the C++ miss. Host RAM is the llama.cpp container peak including charged cache and model loading. See [backend testing](/SickProdigy/llm-backend-testing) for sampling details. One run per assignment gives us a shortlist. It cannot establish parity with Codex in an editor or predict reliability on a large project.

## Seven assignments

| Assignment | Qwen4 | Glimmer | Hermes-Codex |
| --- | --- | --- | --- |
| Python CLI from scratch | Pass · 5m 58s | Pass · 12m 10s | Pass · 3m 02s |
| JavaScript shipment repair | Pass · 3m 52s | Pass · 11m 43s | Pass · 1m 51s |
| Dockerized HTTP service | Pass · 10m 02s | Pass · 9m 37s | Pass · 2m 25s |
| C++ interval repair | Miss · 10m 44s | Pass · 10m 41s | Pass · 2m 29s |
| C# inventory CLI | Pass · 13m 04s | Pass · 12m 04s | Pass · 4m 43s |
| Three interacting features | Pass · 6m 09s | Pass · 11m 41s | Pass · 2m 21s |
| One PR and three revisions | Pass · 26m 03s | Pass · 22m 40s | Pass · 4m 46s |

The [per-commit evidence](milestone-1.json) records all 21 attempts and 30 graded revisions. The disposable forges have been removed. Commit IDs identify measured snapshots. Session token counts come from Hermes and can be cumulative after resume. Do not sum those counts across successive revisions. The [harness repository](/SickProdigy/llm-harness-testing) contains prompts, source seeds and grading code under `fixtures/milestone`.

## Following changes through review

All three agents opened a single linked fork PR and advanced it three times without changing upstream main. Each revision had to preserve the previous behavior. The final request added limit validation, including rejecting booleans on empty input.

| Roster PR | Qwen4 | Glimmer | Hermes-Codex |
| --- | --- | --- | --- |
| Initial repair | 5m 14s | 8m 31s | 1m 45s |
| Trim names and drop blanks | 3m 58s | 5m 05s | 1m 04s |
| Optional Unicode case folding | 4m 07s | 4m 11s | 0m 59s |
| Limit after de-duplication | 12m 44s | 4m 53s | 0m 58s |

Glimmer took longer than Qwen4 on the initial fix, then finished the overall sequence 3m 23s sooner. Qwen4 continued generating for several minutes after publishing the last update. This is why elapsed time includes the handoff.

## How to read the scores

One attempt per model per project. These are observed results from small projects with explicit acceptance criteria. They do not establish unattended reliability on an existing large application. The Docker task constrained the image recipe, and the Python greenfield task started with a project guide and a trivial test. Agents had a checkout and repository guidance. They did not have to initialize a forge account or an empty repository.

Hermes-Codex used GPT-5.6-Sol with the provider’s default context. Its remote inference memory is marked N/A. Each agent ran in a fresh container on the same Hermes 1.0.8 image, with the same focused Gitea tools, task-specific file permissions, starting commit and user request. Only synthetic work went to OpenAI. We used a separate disposable Gitea server for every assignment. No real projects were modified.

Both local models used llama.cpp b13449 on the same 16 GiB P100, one 65,536-token slot, Q4_0 K/V cache, automatic placement, six CPU threads, seed 4271 and a 512-token reasoning budget. The local runs were sequential. Some Codex trials overlapped the Qwen4 window. Other workloads continued on the server. Elapsed time covers agent execution through grading and excludes model loading and fixture provisioning. Each request had a 20-minute limit and a 60-turn agent budget.

## Verification

The operator fetched each PR head into a separate checkout. The grader checked the fork, feature branch, linked upstream issue, base branch and unchanged upstream main. The publication receipt binds tests to the submitted file tree. We checked that new tests failed on the original source and passed on the submission, ran the submitted tests again, checked independent behavior and verified the final reply contained the review URL. Follow-ups also needed to descend from the previous commit on the same PR. The independent checks rejected the starting code and accepted reference fixes before scoring.

We manually checked usage examples for the incident CLI and combined alert options, plus build and run instructions for the container. Qwen4 put Docker instructions in the app module docstring. The Docker grader built only the specified recipe through an isolated builder and queried the non-root service from a second container. In the first Codex deployment check the grader copied a Git 100644 file as 0600, preventing the service user from reading it. We reproduced that error and rechecked the unchanged commit after fixing the mode. The original time includes the failed probe. The JSON lists the 2.7-second recheck separately.

## Why C++ changed the ranking

For the half-open interval from -2147483648 to 2147483647, the correct duration is 4294967295. Qwen4 used a 64-bit accumulator, but the subtraction of two 32-bit endpoints overflowed first. Its published program returned -1 despite passing all 10 submitted tests. A separate build with the undefined-behavior sanitizer confirmed the overflow. Both Glimmer and Hermes-Codex returned 4294967295. This is a reason to run independent boundary tests before merging even when the PR and project tests look complete.

The next useful comparison is a fresh project with a larger existing codebase, an unrelated regression suite and a requirement change after the first PR. Repeat on new seeds before drawing a reliability conclusion.
