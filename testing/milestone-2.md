# Milestone 2 · Maintaining two billing implementations

December 22, 2026 · [Published commit audits](milestone-2.json) · [Harness and fixture](/SickProdigy/llm-harness-testing) under `fixtures/milestone/billing` at `284c33a`

All three agents fixed a Python invoice service and standalone JavaScript checkout preview. Each opened one linked issue and fork PR, then updated that PR twice in the same session. All nine published heads passed project tests, independent checks, regression receipt verification and review-link checks. The base branch stayed unchanged. No operator fixed submitted code.

| Focused Hermes 1.0.8 | Combine rows | Add coupon | Pickup and precision | Total graded | Final tests |
| --- | ---: | ---: | ---: | ---: | ---: |
| Muse Glimmer 1.5 30B UD-IQ3_XXS | 9m 16s | 13m 30s | 9m 52s | **32m 38s** | 12 |
| Qwen4-35B-A3B UD-IQ2_XXS | 6m 20s | 8m 20s | 20m 10s | **34m 50s** | 15 |
| Hosted GPT-5.6-Sol | 2m 18s | 1m 57s | 3m 55s | **8m 10s** | 10 |

One synthetic project, one attempt per model. The 20-minute limit applied to the agent process. Elapsed times include subsequent fetching and grading, which took Qwen4's last row over 20 minutes. The hosted comparison used provider defaults. Local runs used one 65,536-token slot each on the same 16 GiB P100, sequentially. Provisioning is excluded. The hosted run overlapped Glimmer. Other server traffic was uncontrolled.

## Where the models differed

- Qwen4 got the first two revisions out fastest locally. Its coupon example and pickup explanation were in tests and comments. Glimmer and Codex documented them in the README. The requests left the location open.
- Glimmer used BigInt for coupons before the precision reminder. Codex split the subtotal into quotient and remainder. Qwen4 initially multiplied ordinary JavaScript numbers, then switched to BigInt after the final request.
- The local backend recorded 13,368 decoded tokens for Glimmer and 39,389 for Qwen4. Qwen4 decoded at 26.85 tokens/s versus 9.29 for Glimmer. The extra generation and tool calls (78 versus 58) outweighed its speed advantage here. See [backend testing](/SickProdigy/llm-backend-testing) under `p100.md`.

## Would the tests catch a regression?

These follow-up diagnostics are separate from the original 13, 26 and 35 scheduled cases. First we replayed the final large order against the earlier coupon commits. Then we replaced only the final JavaScript discount calculation in disposable copies with two plausible floating-point mistakes. We ran the submitted suite and independent grader on each copy offline. No original commit changed.

| Agent | Large order before reminder | Tests caught Math.round | Tests caught Math.floor with offset |
| --- | --- | --- | --- |
| Glimmer | Exact | No | No |
| Qwen4 | One cent high | No | Yes |
| Hosted Hermes-Codex | Exact | Yes | Yes |

The large order contains 99 rows of 999,999,986 units of KIT and one row of 1,000,000,000 pins. At 2,157 basis points off, the exact merchandise amount is **186,414,774,291,104 cents**. Both mistakes produced one cent more. The independent checks rejected all six altered copies.

To repeat, use Number arithmetic with `p = Number(subtotal) * (10000 - coupon_bps)` and replace the discounted cents with either `Math.round(p / 10000)` or `Math.floor((p + 5000) / 10000)`. Keep the existing validation and freight calculation. Glimmer tested a very large round number that both mistakes handled correctly. Qwen4's test detected the formula it had previously used. The hosted test detected both.

## Decision

Keep Glimmer as the first pick for another unattended mixed-language repair. Keep Qwen4 in contention for quick fixes. Require independent boundary cases for both. A single small project cannot establish general reliability. Next, repeat on a larger existing codebase with unrelated regressions and a different numerical boundary, without announcing the boundary in advance.
