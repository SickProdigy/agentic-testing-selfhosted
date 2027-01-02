# Glimmer on billing and scanner repairs

January 1–2, 2027 UTC · [Ten attempt records](glimmer-milestones.json) · [Qwen4 on the same projects](openq-milestones.md) · [Compare all models](../MODELS.md#longer-projects)

**GSQ-RCO delivered all five PRs.** AtomicChat completed three. In both misses, we found working code in the agent’s checkout that a reviewer could not get from the PR. This is why the delivery check matters for unattended work.

## Billing

Hermes had to fix pricing, add coupon support and then implement pickup and exact rounding on one PR. We replayed a 100-line order against the coupon commit before the explicit precision reminder. Afterward, we introduced [two rounding mistakes](milestone-2.md#would-the-tests-catch-a-regression) separately on offline copies of each passing final PR.

| Build | Attempt | Time | Exact before reminder | Final PR | Errors caught by published tests |
| --- | ---: | ---: | --- | --- | ---: |
| GSQ-RCO | 1 | 30m 40s | Yes | Pass | 0/2 |
| GSQ-RCO | 2 | 31m 37s | Yes | Pass | 0/2 |
| GSQ-RCO | 3 | 33m 16s | Yes | Pass | 0/2 |
| AtomicChat | 1 | 37m 46s | No | Pass | 2/2 |
| AtomicChat | 2 | 49m 30s | Yes | Timed out, stale PR | — |
| AtomicChat | 3 | 32m 48s | No | Pass | 0/2 |

GSQ-RCO averaged **31m 51s**. It got the arithmetic right consistently. All three submitted suites still passed when we reintroduced either one-cent error. The independent grader caught all six. AtomicChat averaged **40m 01s**. Its first suite caught both errors with a large coupon example, but the third missed both.

AtomicChat’s second attempt left the PR at the coupon commit. The published code charged $4.99 for pickup. The unpublished draft passed the final checks but its tests missed both rounding mistakes. We excluded that draft from the published fault totals.

## Scanner replay

Each attempt started from the same stockroom repository. We tested sequence precision, retries and conflicting events separately in Python and JavaScript. Fault counts show how many broken versions the agent’s own tests rejected. The independent grader rejected every altered version.

| Build | Attempt | Time | Final PR | Published faults caught | Supplemental order probe |
| --- | ---: | ---: | --- | ---: | --- |
| GSQ-RCO | 1 | 17m 49s | Pass | 6/6 | Accepted both orders |
| GSQ-RCO | 2 | 15m 52s | Pass | 6/6 | Order sensitive |
| AtomicChat | 1 | 16m 29s | Pass | 4/6 | Accepted both orders |
| AtomicChat | 2 | 20m 21s | No issue or PR | — | Order sensitive in draft |

GSQ-RCO averaged **16m 50.5s**. AtomicChat averaged **18m 25s** including the timeout. Its published tests missed sequence precision in both runtimes. The second draft passed both sets of checks and caught 6/6 injected faults. No reviewer could fetch it, so the published result remains 1/2. The [event-order boundary](milestone-3.md#a-separate-finding-about-event-order) is ambiguous and unscored.

## Reproduction and timing limits

We verified the SHA-256 of both January Muse Glimmer 1.5 30B IQ3_XXS files against the [seven-project records](milestone-1-january.json). The GSQ-RCO and December UD builds share a model alias. Use the file hashes to distinguish them. We used standard llama.cpp without Strata steering.

We matched the starting commits, focused Hermes 1.0.8, Gitea, MCP and llama.cpp b13449 images, 65,536-token context and server seeds to the earlier local trials. Each attempt used a fresh model server and disposable Gitea project on one 16 GiB Tesla P100. See the [server settings](milestone-1-january.md#repeat-the-comparison). Billing seeds were 4271, 7523 and 9149. Scanner used the first two. Each round ran both builds, alternating which went first within each task.

Each agent request had a 20-minute limit. Elapsed times include fetching and grading, exclude startup and model loading, and include failed attempts. The batch supervisor exited after recording AtomicChat billing 2, GSQ-RCO billing 2 and GSQ-RCO scanner 1. We verified each saved result against the checkout and continued with the next fresh project. No scored attempt was replaced. AtomicChat billing 2 coincided with heavy disk pressure. Its final turn took 23m 47s including timeout handling and verification. Treat timings as observations on a shared server, especially that run.

The [comparison tables](../MODELS.md#longer-projects) show peak device usage and the model container’s host memory high-water mark including charged file cache. Samples for GPU, swap, anonymous and file memory were taken about every 15 seconds. All swap readings were zero. The JSON lists those peaks separately because they can occur at different times.
