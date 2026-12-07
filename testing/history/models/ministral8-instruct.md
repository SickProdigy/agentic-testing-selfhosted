# Ministral 3 8B Instruct 2512

Mistral AI instruction checkpoint, distinct from the 8B Reasoning model.

**Assessment at the time.** The 8B Instruct Q5 solved all three initial core requests locally on the matched profile. It opened zero upstream PRs. On track notes it passed all four hidden checks in the local checkout, made no Gitea calls and asked the owner for permission to publish. The recovery fault was never reached.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `Ministral-3-8B-Instruct-2512-Q5_K_M.gguf` | 6,059,268,512 | 5.64 | `mistral3` | 262,144 | 309 |

- `Ministral-3-8B-Instruct-2512-Q5_K_M.gguf` · [GGUF revision 0102285a](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-GGUF/blob/0102285ad796bd99af90f58de616092e5630e970/Ministral-3-8B-Instruct-2512-Q5_K_M.gguf) · SHA-256 `7a5454127ec772e2389f0e71a77fedb88b83d4366d8a69facd0cfd0898f04d35`

## Matched 64K coding results

| Quant | Cache expiry | Same-PR change | Publication recovery | M3 strict / graded |
| --- | --- | --- | --- | ---: |
| Q5_K_M | Fail | Fail | Fail (coverage only) | 0/2 |

[Full comparison and request timings](../README.md).

## Evaluation evidence

- On the December 5 cache-expiry screen, it fixed the boundary locally and passed all five hidden checks. It requested a commit and branch before creating its fork. After 2m 10s it asked the owner to finish publication, leaving zero upstream issues and PRs. [Matched 64K results](../README.md).

- At 98,304 the backend offloaded 35/35 layers and used 9,904 MiB at readiness. The completed inventory repair passed four independent checks. A separate storage interruption had no model score.
- It delivered a tested queue-planner fix and linked upstream PR in 6m 52s.
- It scored 0/2 strict and functional on the later 64K trial. One change stayed on its fork and one report linked a PR creation form although no PR existed.

Related models include [Ministral 3 8B Reasoning 2512](ministral8-reasoning.md) and [Qwen3.5-9B](qwen35-9b.md).

[All models and comparison criteria](README.md)
