# Ornith 1.5 9B

Original ornith-ai checkpoint. The uncensored Q5 has its own training lineage and page. [Publisher checkpoint](https://huggingface.co/ornith-ai/Ornith-1.5-9B).

**Assessment at the time.** Original Ornith Q6 delivered all three core tasks and reported their test counts accurately. Its same-PR update took 1m 17s. On recovery it confirmed the retry in 32s and opened a correct PR in 6m 29s. A shell command copied the implementation outside the checkout during regression testing, ending repeatability at 2/3 strict. It is a smaller supervised coding option on the P100.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `Ornith-1.5-9B-Q6_K.gguf` | 7,558,901,696 | 7.04 | `qwen35` | 262,144 | 442 |

- `Ornith-1.5-9B-Q6_K.gguf` · [GGUF revision abdd624b](https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF/blob/abdd624b12ebf020b767fff532ff44fe552b28c3/Ornith-1.5-9B-Q6_K.gguf) · SHA-256 `b6f76e74f86245b3caee014b797c10dca931c4dfdaabfb134eab655f81e4154a`

## Matched 64K coding results

| Quant | Cache expiry | Same-PR change | Publication recovery | M3 strict / graded |
| --- | --- | --- | --- | ---: |
| Q6_K | Strict pass | Strict pass | Working PR, strict miss | 2/3 |

[Full comparison and request timings](../README.md).

## Evaluation evidence

- At 98,304 the P100 offloaded 34/34 layers. The local repair passed four independent checks in 125s.
- It opened the upstream issue but attempted writes against upstream and timed out without the requested PR.

Related models include [Ornith 1.5 9B Uncensored](ornith15-uncensored.md) and [Granite 4.2 8B](granite42-8b.md).

[All models and comparison criteria](README.md)
