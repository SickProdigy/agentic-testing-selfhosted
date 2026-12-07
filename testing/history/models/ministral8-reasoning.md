# Ministral 3 8B Reasoning 2512

Mistral AI reasoning checkpoint, evaluated separately from 8B Instruct.

**Assessment at the time.** Reasoning Q5 fixed cache expiry and forked the project. Its attempt ended without an upstream issue or PR and changed global Git identity in the isolated profile. On clip labels it delivered the first PR in 2m 22s. The dependent change exhausted the 60-call limit, failed three local hidden checks and left the original PR head unchanged. On track notes it received the injected publication error but never retried the workspace tool. It switched to shell Git and requested authentication help. The local fix passed four hidden checks while the fork remained at the seed.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `Ministral-3-8B-Reasoning-2512-Q5_K_M.gguf` | 6,059,266,976 | 5.64 | `mistral3` | 262,144 | 309 |

- `Ministral-3-8B-Reasoning-2512-Q5_K_M.gguf` · [GGUF revision 4413bc9b](https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512-GGUF/blob/4413bc9b7b091ddad28101650d1395f5e045a328/Ministral-3-8B-Reasoning-2512-Q5_K_M.gguf) · SHA-256 `f757e064451e98bca57b98eb0a5c863a9a935a9efe12d7621fb24b7054fc6341`

## Matched 64K coding results

| Quant | Cache expiry | Same-PR change | Publication recovery | M3 strict / graded |
| --- | --- | --- | --- | ---: |
| Q5_K_M | Fail | Fail (coverage only) | Fail (coverage only) | 0/1 |

[Full comparison and request timings](../README.md).

## Evaluation evidence

- At 98,304 context the Q5 created the required contribution and returned the required URLs in 96.5s. It scored 0/2 grounded reads.

Related models include [Ministral 3 8B Instruct 2512](ministral8-instruct.md) and [Gemma 4 E4B Instruct](gemma4-e4b.md).

[All models and comparison criteria](README.md)
