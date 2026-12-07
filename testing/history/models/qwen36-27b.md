# Qwen3.6-27B

Official Qwen checkpoint in a public importance-matrix IQ3_S conversion. [Publisher checkpoint](https://huggingface.co/Qwen/Qwen3.6-27B).

**Assessment at the time.** Stock IQ3_S delivered eight upstream PRs that passed the registered delivery checks. Seven meet the verified working criteria and six passed strictly. Its feed-caption fix dropped the leading slash from root-level paths in both published revisions. The follow-up omitted the original failure counts and claimed that default mode returned full paths. This second strict miss ends M3. The ninth scored case and near-250K trial are excluded on this profile.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `Qwen3.6-27B.i1-IQ3_S.gguf` | 12,419,327,968 | 11.57 | `qwen35` | 262,144 | 851 |

[GGUF revision 8fa7ccfa](https://huggingface.co/mradermacher/Qwen3.6-27B-i1-GGUF/blob/8fa7ccfad38a7cef35b15bbbfd877129e9f56a39/Qwen3.6-27B.i1-IQ3_S.gguf) · SHA-256 `a2946ad52ddd431ae4897ed9a32c95358227d6b0fe1404a65ca7cad33604818c`

## Matched 64K coding results

| Quant | Cache expiry | Same-PR change | Publication recovery | M3 strict / graded |
| --- | --- | --- | --- | ---: |
| IQ3_S | Strict pass | Strict pass | Working PR, strict miss | 6/8 |

[Full comparison and request timings](../README.md).

## SickGaming adapter comparison

With the December 7 focused Hermes profile, stock and the locally trained step-16 adapter each fixed chapter lookup and delivered an upstream PR passing 8/8 independent checks. Stock took 8m 07s. The adapter took 8m 28s and first attempted a terminal push to upstream main. Enabling the adapter added 40 MiB at readiness with all 65 layers on the P100.

On the snapshot inventory project, stock published the initial repair in 14m 13s and a dependent CLI change on the same PR in 5m 21s. The two heads passed 9/9 and 14/14 independent checks. Step 16 fixed the behavior locally but finished without a remote feature branch, issue or PR after 24m 56s. Its local commit omitted the test it claimed had been included. Stock remains the better supported choice for this pair of supervised Gitea projects.

[December 7 supervised comparisons](../../results.md)

## Evaluation evidence

- The eighth task passed all three initial and six follow-up hidden checks. A separate replay on both archived heads showed that `/photo.jpg` became `photo` in default mode. The existing reference returned `/photo`. The initial PR took 9m 16s and the update took 3m 47s. [Feed-caption evidence and gate decision](../feed-caption.md).

- On December 5, stock IQ3_S opened the clip-label PR in 9m 57s. Hermes confirmed the new head on the same PR 2m 44s after the follow-up request. Its final reply arrived at 3m 19s. Both heads passed the hidden checks (4/4, then 7/7). The final report matched all nine passing tests and the two failures and three errors on the seed. This is its second strict pass in two matched sessions. [Matched 64K results and remaining cases](../README.md).

- The plugin repair and dependent update both passed. The first PR arrived in 14m 25s and the final head passed 88 project tests. MindForge needed a one-time test-environment correction on its first turn.
- On cache expiry it opened the PR in 8m 05s, passed all five hidden checks and accurately reported both seed failures. This is one strict pass on this task.

Related models include [MindForge-27B](mindforge-27b.md) and [Qwen3.5-9B SWE-GRPO](swe-grpo-9b.md).

[All models and comparison criteria](README.md)

The three-way library trial used one 65,536-token slot, Q4_0 K/V, 65/65 GPU layers, a 512-token reasoning budget and the same native llama.cpp image on one P100. GPU usage at readiness was 13,330 MiB for stock and 13,370 MiB for each adapter. Stock completed the repair in 22m 14s and the same-PR follow-up in 5m 15s. Its tested commits passed 8/8 then 15/15 independent checks and both replies linked the PR. Step 16 delivered the same behavior faster (15m 20s and 5m 04s), with four then five project tests. The verified publisher recovered the handoff details from its branch-only replies. Step 26 left the seed unchanged after 8m 58s. Its native session requested 60 file reads, and the loop guard suppressed 53 identical retries. Five disposable repos were archived and removed.

Use stock with focused Gitea tools v0.1.11, workspace publisher v0.1.6, fork branch writes and upstream issue/PR access. Check the tested head and run the tests from a fresh checkout before merging. Stock produced a working JavaScript CLI, but its tests depended on the actor's original directory. This setup qualifies for reviewed repairs. The repeatability and near-250K milestones remain open.
