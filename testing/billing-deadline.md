# Billing follow-up · Time limits and test-writing guidance

December 26, 2026 UTC · [Six attempt audits](billing-deadline.json) · [Original three attempts per model](milestone-2-repeats.md)

**Keep the 20-minute default and independent grading.** All three standard-profile repeats finished the final agent request in under 12 minutes. The only attempt that used the extension still failed to publish the pickup change. The test-writing instruction did not improve detection of the two rounding mistakes in eligible published versions.

## Results

We selected the three local model and seed pairs that timed out previously. Every attempt started with a new copy of the entire project. This is a targeted diagnostic, not a random sample or an overall model ranking.

| Model and server seed | Earlier 20-minute run | 30-minute final limit | Same limit plus guidance |
| --- | --- | --- | --- |
| Qwen4 IQ2_XXS 7523 | Correct PR, no final link | Pass · 23m 49s | Incorrect rounding · 14m 12s |
| Glimmer IQ3_XXS 7523 | Pickup stayed local | Pass · 35m 15s | Pickup stayed local · 55m 43s |
| Qwen4 IQ2_XXS 9149 | Pickup stayed local | Two extra issues · 24m 29s | Pass · 31m 47s |

Whole-attempt times include all three requests and grading. They exclude provisioning and model loading. The first two requests kept the original 20-minute agent limit. The final request was allowed 30 minutes in both new groups. The full workflow requires correct code, passing tests, a single issue, linked fork PR, advancing commits and a returned review link. A second issue is a miss under this trial's one-issue rule.

| Observed across the three selected attempts | Standard profile | With guidance |
| --- | ---: | ---: |
| Correct published code through all requests | 3/3 | 1/3 |
| Complete workflow | 2/3 | 1/3 |
| Mean elapsed, including failed attempts | 27m 51s | 33m 54s |
| Rounding errors caught by tests on correct final PRs | 0/6 | 0/2 |

## What changed

The model files, Hermes 1.0.8 image, llama.cpp image, MCP and forge images, starting commit, prompts, tool permissions, 60-turn cap, single 65,536-token slot and 512-token reasoning budget matched the earlier attempts. The local order was Qwen4 7523, Glimmer 7523, Qwen4 9149, then reversed. The first group ran before the second. We verified that the generated profiles for each pair differed only by this sentence.

> When writing regression tests, verify that they fail against plausible incorrect implementations, particularly around numerical boundaries, validation and unexpected inputs.

All six attempts used separate agents and disposable Gitea instances. This design cannot rule out run-to-run variation. Reusing a seed did not reproduce the old trajectories. The hosted reference was not rerun.

## What the audits found

- **Time.** Standard final agent times were 607, 671 and 704 seconds rounded. None needed extra time. In the guided Glimmer run the PR still had the coupon commit at the 20-minute sample and at timeout. Offline, the draft passed project tests but Node still charged 499 cents for pickup. Its final request took 30 minutes plus container shutdown and grading. Total elapsed is not agent execution time.
- **Correctness.** Guided Qwen4 7523 rounded the discount and subtracted it. For 6,945 cents at half off, the contract requires rounding the remaining 3,472.5 cents up to 3,473. The PR returned 3,472. Its own 22 tests passed. One test comment said 500 cents while its assertion expected 499. The independent grader rejected the coupon revision and the final revision.
- **Precision.** Both standard Qwen4 coupon revisions were one cent high before the explicit precision reminder. Guided Qwen4 9149 got the large order right early but its 25 tests missed both deliberately introduced rounding mistakes. Both Glimmer coupon revisions passed the early probe. Guided Qwen4 7523 failed a simpler tie check and is excluded from that probe.
- **Delivery.** Standard Qwen4 9149 updated one PR and returned the link each time, but opened a separate issue for each revision. All three commits passed the code checks. This makes a useful case for tracking publication and issue count separately.

We applied the [original two arithmetic changes](milestone-2-repeats.md) to disposable copies of the four correct published final implementations. All eight altered copies failed independent checks while their submitted tests stayed green. We excluded incorrect or stale versions from this diagnostic.

## Next experiment

Keep the original profile as the control. Give a separate reviewer the written contract and published diff, with no hidden test inputs or answers. Require an independently calculated example before accepting the result. On the existing saved attempts, measure both incorrect PRs caught and correct PRs wrongly rejected before another long GPU sweep. The harness audit already supports a strict exit status for automation. [Runner and grading instructions](/SickProdigy/llm-harness-testing) are in `fixtures/milestone/billing`.
