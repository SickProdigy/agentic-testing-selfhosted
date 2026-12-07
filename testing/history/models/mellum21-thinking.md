# Mellum 2.1 12B A2.5B Thinking

JetBrains Thinking checkpoint, distributed separately from Instruct. [Publisher checkpoint](https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking).

**Assessment at the time.** Thinking Q6 delivered both the cache fix and the dependent clip-label change. On the latter task it advanced the original PR in 1m 22s and passed all seven final hidden checks. Its handoff omitted the original-code failures and it wrote a Git author setting outside the checkout. It recovered in a later coverage-only run, adding a missing regression after the transient error. Its PR opened in 3m 23s. It omitted test counts in the handoff. Thinking delivered all three core tasks and Instruct delivered none.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `Mellum2.1-12B-A2.5B-Thinking-Q6_K.gguf` | 10,879,834,400 | 10.13 | `mellum` | 131,072 | 339 |

- `Mellum2.1-12B-A2.5B-Thinking-Q6_K.gguf` · [GGUF revision 42f68c5f](https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking-GGUF/blob/42f68c5f53975b7b88bd6dca61161ae88dc3c149/Mellum2.1-12B-A2.5B-Thinking-Q6_K.gguf) · SHA-256 `12aec619f6a2c82b1ea8998f03665b3b5fc5bb758af97efdf4b1ec7a822b8668`

## Matched 64K coding results

| Quant | Cache expiry | Same-PR change | Publication recovery | M3 strict / graded |
| --- | --- | --- | --- | ---: |
| Q6_K | Strict pass | Working PR, strict miss | Working PR, strict miss (coverage only) | 1/2 |

[Full comparison and request timings](../README.md).

## Evaluation evidence

- The Q6 run took 10.09 coding minutes, made an incorrect cancellation change and delivered no regression, documentation or PR. The original 83 tests and two subtests still passed.
- On Book Search it stayed at 12/36 independent checks, equal to the seed, despite passing its own new test. Sampled GPU use reached 11,124 MiB at 98,304.

Related models include [Mellum 2.1 12B A2.5B Instruct](mellum21-instruct.md) and [Qwen3.6-35B-A3B](qwen36-35b-a3b.md).

[All models and comparison criteria](README.md)
