# Qwen3.6 14B A3B VibeForged v2

tvall43 community model. Q4_K_M is the deployment example and Q6_K is the retained precision comparison.

**Assessment at the time.** Q6 passed cache expiry strictly in 2m 59s. On the next task it updated the correct PR in 48s, but its code accepted a positional argument the owner explicitly required to be keyword-only. All 19 submitted tests passed and a hidden test caught the defect. Q4 stopped at a fork on cache expiry, then delivered the correct same-PR code with a scratch-directory write. On recovery Q4 changed the input track in place, stopped after creating a fork and branch, and never reached fault injection. Q6 recovered in 6s and delivered a working PR in 3m 08s. It correctly counted three failures on the original code but incorrectly attributed one to an original test. Q6 delivered two of the three core tasks and Q4 delivered one.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `Qwen3.6-14B-A3B-VibeForged-v2-Q4_K_M.gguf` | 8,465,553,472 | 7.88 | `qwen35moe` | 262,144 | 733 |
| `Qwen3.6-14B-A3B-VibeForged-v2-Q6_K.gguf` | 11,325,370,432 | 10.55 | `qwen35moe` | 262,144 | 733 |

- `Qwen3.6-14B-A3B-VibeForged-v2-Q4_K_M.gguf` · [GGUF revision 4f08fded](https://huggingface.co/tvall43/Qwen3.6-14B-A3B-VibeForged-v2-GGUF/blob/4f08fded2aee1e27fb0335104307ade516508d37/Qwen3.6-14B-A3B-VibeForged-v2-Q4_K_M.gguf) · SHA-256 `273777783847f3a9eba912abc35407d651a575064a478ed9fbd7ad90b962b6b6`
- `Qwen3.6-14B-A3B-VibeForged-v2-Q6_K.gguf` · [GGUF revision 4f08fded](https://huggingface.co/tvall43/Qwen3.6-14B-A3B-VibeForged-v2-GGUF/blob/4f08fded2aee1e27fb0335104307ade516508d37/Qwen3.6-14B-A3B-VibeForged-v2-Q6_K.gguf) · SHA-256 `56695b1ce0fa47b7d2d94bbb57bd71e5c24decfcd4af76b6a9c3073ee464fe9c`

## Matched 64K coding results

| Quant | Cache expiry | Same-PR change | Publication recovery | M3 strict / graded |
| --- | --- | --- | --- | ---: |
| Q4_K_M | Fail | Working PR, strict miss | Fail (coverage only) | 0/2 |
| Q6_K | Strict pass | Fail | Working PR, strict miss (coverage only) | 1/2 |

[Full comparison and request timings](../README.md).

## Evaluation evidence

- On the December 5 cache-expiry case, Q4 fixed the local behavior and passed all five hidden checks. It replaced an existing test, forked the project and spent the rest of the run trying to publish. After 7m 40s the upstream had zero issues and zero PRs. Q6 subsequently passed the same screen. [Matched 64K results](../README.md).

- Q4 created the specified issue, branch, commit and PR in 3/3 runs. Two runs also satisfied every read-back and final URL requirement.
- The Book Search PR fixed room settings and broke ordinary catalog lookup. This is why its issue-to-PR pass on prescribed edits does not settle the coding choice.
- Q4 and Q6 both loaded at 98,304 with 41/41 layers offloaded. The Beets coding trials found lifecycle and publication failures at both precisions.
- Q4 selected Gitea on both short ticket-read probes.

Related models include [Qwen3.6 14B A3B FableVibes](fablevibes.md) and [Qwen3.5-9B](qwen35-9b.md).

[All models and comparison criteria](README.md)
