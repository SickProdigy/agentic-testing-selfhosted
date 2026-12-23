# Milestone 2 · Three billing attempts per model

December 22–23, 2026 UTC · [Per-request evidence](milestone-2-repeats.json) · [Recalculate totals](summarize_billing.py) · [Original trial and rounding formulas](milestone-2.md)

Both local models published the correct final change twice. Glimmer also returned the review link twice, Qwen4 once. Hosted Hermes-Codex completed the entire workflow three times. All nine attempts passed the scheduled first and second stages. Every missed handoff occurred on the third request.

| Focused Hermes 1.0.8 | Attempt 1 | Attempt 2 | Attempt 3 | Mean elapsed | Passing final PR | Full workflow |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Glimmer 1.5 IQ3_XXS | 32m 38s | 43m 35s* | 39m 45s | 38m 39s | 2/3 | 2/3 |
| Qwen4 IQ2_XXS | 34m 50s | 32m 53s* | 43m 32s* | 37m 05s | 2/3 | 1/3 |
| Hosted GPT-5.6-Sol | 8m 10s | 6m 57s | 7m 55s | 7m 41s | 3/3 | 3/3 |

An asterisk marks a 20-minute agent timeout on the final request. Means include these attempts. They measure time spent through grading and exclude provisioning, diagnostic reruns and loading. A timeout cuts off further work, so the mean cannot predict how long a successful completion would have taken. The timer covers the agent process. Fetching and grading afterward can take a row past 20 minutes.

| Mean per request | Combine repeated rows | Add coupons | Pickup and exact arithmetic |
| --- | ---: | ---: | ---: |
| Glimmer | 10m 00s | 12m 34s | 16m 06s |
| Qwen4 | 6m 29s | 10m 22s | 20m 14s |
| Hosted | 2m 28s | 2m 12s | 3m 00s |

Times round independently. Run `python3 testing/summarize_billing.py` from the repository root to reproduce the tables.

## Three different outcomes at the deadline

- **Qwen4 attempt 2** advanced the same PR. The published code passed all 35 cases. Hermes timed out before returning the final link.
- **Glimmer attempt 2 and Qwen4 attempt 3** left the previous coupon revision on the PR. It charged 499 cents for pickup. Both unfinished workspaces passed all 35 independent cases and the project suite when graded separately offline. Neither draft counts as a delivered fix.
- **The other six attempts** published the final change, passed the tests and returned the link. The audits verify one linked issue and fork PR, unchanged main, regression receipts and advancing commits. The two stale heads are repeated observations of earlier commits.

## Precision and regression coverage

We replayed the same large order against each published coupon revision before the explicit reminder about precision. Both hosted Codex and Glimmer were exact on 3/3. Qwen4 was one cent high on 3/3. All nine final implementations handled it, including the two unpublished drafts. The early probe is an extra diagnostic outside the scheduled coupon checks.

We also replaced the final JavaScript calculation in disposable copies with each of the two rounding mistakes from the original trial. The independent grader rejected both alterations on every attempt. The table counts detections by the submitted tests. Each number is out of two.

| Model | Attempt 1 | Attempt 2 | Attempt 3 | Published detections |
| --- | ---: | ---: | ---: | ---: |
| Glimmer | 0 | 2 in draft | 0 | 0/4 |
| Qwen4 | 1 | 0 | 0 in draft | 1/4 |
| Hosted | 2 | 0 | 2 | 4/6 |

Drafts are excluded from the published totals. These are repeated checks of two formulas on one project. The ranking differed on [scanner replay](milestone-3.md). Keep independent boundary checks even when a model produces correct code and a large test suite.

## Method and next decision

The same seed commit, original prompts, focused tools, 60-turn limit, test cases and 20-minute per-request deadline applied across fresh disposable Gitea projects. The three local rounds used server seeds 4271, 7523 and 9149. Local order was Glimmer then Qwen4, Qwen4 then Glimmer, Glimmer then Qwen4. The hosted provider used defaults. Server load varied. One additional Qwen4 runner process was terminated during its third request after two successful stages (340 and 387 seconds). We retained that partial record privately and restarted the same seed. It is excluded as an infrastructure interruption. All model timeouts are included.

Keep Glimmer first for unattended billing work and Qwen4 available for fast initial repairs. Three attempts are a small sample. The next controlled trial should change only the final-request time allowance, from 20 to 30 minutes. Measure whether the extra time produces a passing published head and a returned PR link. Keep the original 20-minute observations visible. Evaluate any new test-writing instruction separately.
