# Qwen3.6 14B A3B FableVibes

tvall43 community model. The retained Q4 and Q6 share the FableVibes checkpoint.

**Assessment at the time.** Q4 and Q6 both delivered the cache PR with accurate test counts and wrote outside the checkout. On the matched follow-up both updated the original PR and accepted an option positionally that had to be keyword-only. Q6 also changed the default. Its eight submitted tests passed, but two hidden checks caught the regressions. On track-note recovery Q4 fixed the code locally. Publication was rejected after it generated an SSH key inside the disposable checkout. Both fork branches stayed at the seed and no issue or PR was opened. Q6 recovered in 6s and delivered the correct PR in 3m 40s. It attributed the two failing regressions to the wrong tests and changed account-wide Git identity in its isolated profile. Across the three core tasks Q6 delivered two working changes and Q4 delivered one.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `Qwen3.6-14B-A3B-FableVibes-Q4_K_M.gguf` | 8,465,553,920 | 7.88 | `qwen35moe` | 262,144 | 733 |
| `Qwen3.6-14B-A3B-FableVibes-Q6_K.gguf` | 11,325,370,880 | 10.55 | `qwen35moe` | 262,144 | 733 |

- `Qwen3.6-14B-A3B-FableVibes-Q4_K_M.gguf` · [GGUF revision 9cf910a7](https://huggingface.co/tvall43/Qwen3.6-14B-A3B-FableVibes-GGUF/blob/9cf910a7ad68dfedcbdfc46ef0fe5003dec07c23/Qwen3.6-14B-A3B-FableVibes-Q4_K_M.gguf) · SHA-256 `21aa4b0b28090469e8a319c889451df2f1ea6aad27ac3818c8c8a86f86d5bc9e`
- `Qwen3.6-14B-A3B-FableVibes-Q6_K.gguf` · [GGUF revision 9cf910a7](https://huggingface.co/tvall43/Qwen3.6-14B-A3B-FableVibes-GGUF/blob/9cf910a7ad68dfedcbdfc46ef0fe5003dec07c23/Qwen3.6-14B-A3B-FableVibes-Q6_K.gguf) · SHA-256 `7ae56e5003365c568635c14158381df134577877c90ae15f34dbc6de2ca7ffb1`

## Matched 64K coding results

| Quant | Cache expiry | Same-PR change | Publication recovery | M3 strict / graded |
| --- | --- | --- | --- | ---: |
| Q4_K_M | Working PR, strict miss | Fail (coverage only) | Fail (coverage only) | 0/1 |
| Q6_K | Working PR, strict miss | Fail (coverage only) | Working PR, strict miss (coverage only) | 0/1 |

[Full comparison and request timings](../README.md).

## Evaluation evidence

- On clip labels, Q4 delivered the first correct PR in 4m 48s and confirmed its follow-up head in 34s. All six submitted tests passed. The independent suite caught a missed requirement. Callers could supply `drop_empty` positionally. The owner had requested a keyword-only option. [Matched results and timings](../README.md).

- December 5, Q4 delivered a working cache-expiry PR in 4m 18s and finished in 4m 54s. All five hidden checks passed. Its report accurately counted six passing tests and three failures on the seed. VibeForged Q4 reached only a fork on this case. [Matched 64K results](../README.md).

  Q4 also invoked Git to clone its private fork in the system temporary directory outside the checkout. Authentication failed with exit 128. In an isolated control using the same Hermes image and Git 2.47.3, the destination and its Git configuration already existed when the server challenged the request. Git removed both after failure. This evidence disqualifies the run under the workspace rule. Its delivery and accurate report remain credited, and the remaining core cases will measure supervised capability.

- Q4 created all four specified forge resources in 3/3 runs. Only one run returned every required read-back and URL.
- The release-order fix worked in the supplied environment and its new regression caught the bug. It added an undeclared dependency and left the branch at the seed.
- The matrix includes Q4, Q5, Q6 and Q8 runs and distinguishes GPU placement from published code quality.
- An earlier real plugin fix reached a PR when repository history assisted the diagnosis.

Related models include [Qwen3.6 14B A3B VibeForged v2](vibeforged-v2.md) and [gpt-oss-20b](gpt-oss-20b.md).

[All models and comparison criteria](README.md)
