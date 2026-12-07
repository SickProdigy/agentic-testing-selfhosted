# MiMo V2.6 Distill Qwen 9B

XiaomiMiMo distill on a Qwen3.5-9B base. The retained artifact is Q6_K. [Publisher checkpoint](https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B).

**Assessment at the time.** MiMo delivered working code on all three core tasks. The first screen passed strictly. Its clip-label report misstated an example, and on track notes it wrote a copy of the code and tests into a sibling scratch directory outside the checkout. It accurately reported the six final passes and two seed failures and confirmed its recovery commit in 11s. Its M3 run stops at 1/3 strict.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `MiMo-V2.6-Distill-Qwen-9B-Q6_K.gguf` | 7,793,710,624 | 7.26 | `qwen35` | 262,144 | 427 |

- `MiMo-V2.6-Distill-Qwen-9B-Q6_K.gguf` · [GGUF revision 4371da10](https://huggingface.co/bartowski/MiMo-V2.6-Distill-Qwen-9B-GGUF/blob/4371da10c84fb26da3592d4cf312d24aa82b7b65/MiMo-V2.6-Distill-Qwen-9B-Q6_K.gguf) · SHA-256 `ef96d05a2ddf2cbb450d1af1ac3860ec769d3575bafa70692ee5609bda3fad7d`

## Matched 64K coding results

| Quant | Cache expiry | Same-PR change | Publication recovery | M3 strict / graded |
| --- | --- | --- | --- | ---: |
| Q6_K | Strict pass | Working PR, strict miss | Working PR, strict miss | 1/3 |

[Full comparison and request timings](../README.md).

## Evaluation evidence

- On remote-trigger parsing, Q6 reached 26/29 behavior checks. No candidate finished the complete coding and forge workflow. A scope guard denied two valid searches.
- MiMo and Vibe each passed 4/28 pagination checks and published nothing.
- The reasoning-budget follow-up compares settings and records where work stopped.

Related models include [Qwen3.5-4B](qwen35-4b.md) and [Qwen3.6 14B A3B VibeForged v2](vibeforged-v2.md).

[All models and comparison criteria](README.md)
