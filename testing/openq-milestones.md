# OpenUncensored Qwen4 on billing and scanner repairs

January 1, 2027 · [Five attempt records](openq-milestones.json) · [Compare models](../MODELS.md#longer-projects) · [Seven shorter projects](milestone-1-january.md)

**Four of five attempts delivered a working PR and a review link.** OpenUncensored Qwen4 35B A3B IQ2_M had the fastest local mean on both projects. The billing failure is why we would still require an independent check before merging money calculations.

## Billing · 2 of 3 complete

Each attempt started fresh. Hermes had to repair pricing, add coupons, then support pickup and exact rounding on the same PR. Times include verification. The final column measures whether the submitted tests caught two rounding errors injected separately into copies of a passing PR.

| Attempt | Pricing | Coupon | Pickup and precision | Total | Published result | Faults caught |
| --- | ---: | ---: | ---: | ---: | --- | ---: |
| 1 | 4m 31s | 7m 15s | 12m 47s | 24m 33s | Pass | 1/2 |
| 2 | 5m 07s | 6m 36s | 3m 59s | 15m 42s | Pass | 0/2 |
| 3 | 5m 02s | 8m 12s | 20m 20s | 33m 34s | Coupon check failed, final turn timed out | — |

The mean was **24m 36s** including the timeout. Before the precision reminder, all three JavaScript previews were one cent high on a 100-line order. Attempts 1 and 2 fixed it using BigInt. Only the first suite caught the floor-based rounding error. Both missed the Math.round variant. The independent grader rejected all four altered copies. [Rounding formulas and original task](milestone-2.md)

### What went wrong on attempt 3

A discount reduced a $69.45 order to $34.73. Shipping qualified as free before the discount, but the preview added $4.99. The submitted tests passed. The independent coupon check failed. We ran the large order separately because the shipping failure stopped the normal check first.

The final turn reached the 20-minute agent deadline. The PR stayed at the coupon commit. The unpublished draft fixed the large order but still charged shipping, so it earned no credit. The recorded 20m 20s includes grading.

## Scanner replay · 2 of 2 complete

Both PRs passed the scheduled checks. We then broke retry handling, sequence precision and conflict detection separately in each runtime. Each cell below lists the faults the submitted tests detected.

| Attempt | Elapsed | Python | JavaScript | Total caught |
| --- | ---: | --- | --- | ---: |
| 1 | 9m 10s | All three | All three | 6/6 |
| 2 | 9m 13s | Retry, conflict | Retry | 3/6 |

The mean was **9m 11.5s**. The independent grader caught all twelve changes. Both PRs accepted both event orders in Python and JavaScript at both integer boundaries. This supplemental probe is outside the score because the [scanner contract leaves intermediate sums ambiguous](milestone-3.md#a-separate-finding-about-event-order).

The December UD Glimmer build caught 12/12 scanner faults and UD Qwen4 caught 4/12. This January build caught 9/12. Two runs show how much the generated tests can vary. The Qwen files differ in both tuning and quantization, so we cannot attribute the change to either one alone.

## Test setup and memory

We used the [January IQ2_M file and settings](milestone-1-january.md#repeat-the-comparison) on a 16 GiB Tesla P100 with focused Hermes 1.0.8, llama.cpp b13449 and a 65,536-token context. We checked the repository starting commits, server seeds, context and Hermes, Gitea, MCP and backend image IDs against the December local records. Each attempt had its own disposable Gitea instance and a fresh model server. Loading and provisioning are excluded from elapsed times.

| Task | Server seed | Peak VRAM | Peak host incl. cache | Sampled anonymous RAM |
| --- | ---: | ---: | ---: | ---: |
| Billing 1 | 4271 | 13,436 MiB | 8.79 GiB | 3.19 GiB |
| Billing 2 | 7523 | 13,436 MiB | 8.97 GiB | 2.70 GiB |
| Billing 3 | 9149 | 13,436 MiB | 9.42 GiB | 5.26 GiB |
| Scanner 1 | 4271 | 13,436 MiB | 9.16 GiB | 2.90 GiB |
| Scanner 2 | 7523 | 13,436 MiB | 8.96 GiB | 2.82 GiB |

Host peak is the llama.cpp container's memory high-water mark, including charged file cache. Anonymous memory is part of that usage. Peaks can occur at different times. GPU use, anonymous memory and swap were sampled about every 15 seconds, including model loading. All swap readings were zero. These figures cannot tell us exactly how many bytes of weights ran on the CPU.
