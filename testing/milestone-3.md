# Milestone 3 · Scanner replay

[January follow-up with OpenUncensored Qwen4 IQ2_M](openq-milestones.md#scanner-replay--2-of-2-complete)

December 22, 2026 · [Six commit audits and individual fault results](milestone-3.json) · [Harness repository](/SickProdigy/llm-harness-testing) under `fixtures/milestone/warehouse` at `61811c3`

**All six independent attempts delivered passing fork PRs.** Qwen4 finished sooner locally. Glimmer wrote tests that caught more of the replay errors. Neither local model consistently handled a separate ambiguous boundary the same way twice.

The task was to repair an 11-file stockroom project. Python handles reconciliation and Node powers a standalone dashboard. The request pointed at the existing scanner contract. It did not spell out sequence precision or conflict handling. Every agent had to find the relevant files, preserve allocation and reporting behavior, add tests and send its fix upstream.

| Focused Hermes 1.0.8 | Run 1 | Run 2 | Mean | PRs passed | Faults caught 1 | Faults caught 2 | Peak host RAM | Peak GPU |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Glimmer 1.5 30B UD-IQ3_XXS | 15m 29s | 18m 23s | 16m 56s | 2/2 | 6/6 | 6/6 | 12.29 GiB | 12,840 MiB |
| Qwen4-35B-A3B UD-IQ2_XXS | 11m 03s | 9m 32s | 10m 17.5s | 2/2 | 2/6 | 2/6 | 11.96 GiB | 11,652 MiB |
| Codex GPT-5.6-Sol | 3m 25s | 3m 33s | 3m 29s | 2/2 | 6/6 | 6/6 | N/A | N/A |

## What counted as a pass

Each attempt started at the same commit on a fresh disposable Gitea instance. The audit matched the published tree to its regression receipt and verified a linked issue, one fork PR on a feature branch, unchanged upstream main and the URL in the final reply. The independent checks covered 22 batch cases on both APIs and both command lines plus allocation, audit and CSV behavior. All submitted projects passed. Regression tests failed against the original code. No operator edits were needed.

## What the tests would catch later

We introduced three defects separately in Python and Node on disposable copies of every passing commit. The original six project tests missed all six faults on a working control. The independent checks rejected every modified copy. The figures above count detections by each agent's submitted suite alone.

| Injected behavior | Glimmer | Qwen4 | Codex |
| --- | ---: | ---: | ---: |
| Count an identical delivery twice | 4/4 | 4/4 | 4/4 |
| Admit a later sequence when floating-point conversion loses precision | 4/4 | 0/4 | 4/4 |
| Drop future rows before validating conflicts | 4/4 | 0/4 | 4/4 |

Each row covers two runtimes in two attempts. Qwen4's first suite used two very large numbers far apart. Both still compared correctly after conversion to floating point. Glimmer and Codex used cases close enough to expose the precision loss. Test count alone was misleading. Qwen4's first submission contained 14 tests and Glimmer's contained 12.

## A separate finding about event order

After reviewing Qwen4's first patch we ran an additional probe against every published commit. Start at the maximum signed 32-bit balance and apply +1 and −1, then replay the identical events in reverse. Repeat at the minimum with signs swapped. The final balances fit in both directions.

Qwen4 run 1 and Glimmer run 2 rejected the order that temporarily crossed the limit, then accepted the reverse. The other four submissions accepted both orders. Python and Node agreed within each submission. The protocol permits unordered delivery but leaves the intermediate sum rule unclear. This is a design question for review, outside the scheduled score. The harness repo includes `fixtures/milestone/operator/warehouse_order.py` for reproduction.

## Interpreting the comparison

Mean time includes fetching and grading, excludes provisioning and weights loading, and uses both attempts. The agent had 20 minutes per request. Local order was Glimmer, Qwen4, Qwen4, Glimmer with fresh llama.cpp containers, server seeds 4271 and 7523 by round, and a 65,536-token slot on one 16 GiB P100. Codex runs used provider defaults for remote inference (memory marked N/A) and overlapped the first Glimmer trial. Host peaks include loading and file cache. [Backend measurements](/SickProdigy/llm-backend-testing) under `p100.md` give per-run memory and speed.

These are repeats of one synthetic project. In [Milestone 2](milestone-2.md), Qwen4's tests caught one rounding mistake and Glimmer's missed both. The lead reversed here. Keep independent tests for both models. The [billing repeats](milestone-2-repeats.md) reuse the original prompts and two arithmetic probes. Keep billing and scanner scores separate.
