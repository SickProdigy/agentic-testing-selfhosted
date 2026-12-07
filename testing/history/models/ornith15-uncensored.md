# Ornith 1.5 9B Uncensored

Community derivative of ornith-ai/Ornith-1.5-9B. Its results belong to the uncensored Q5 build.

**Assessment at the time.** The uncensored Q5 delivered all three core tasks, with zero strict passes. It recovered in 10s, opened its recovery PR in 4m 51s and accurately reported the two original failures and five passes. A shell copy outside the assigned checkout repeated the scope violation observed on the same-PR task. Original Ornith Q6 also delivered three working tasks and passed the first two strictly.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `Ornith-1.5-9B-uncensored.Q5_K_M.gguf` | 6,467,970,208 | 6.02 | `qwen35` | 262,144 | 427 |

- `Ornith-1.5-9B-uncensored.Q5_K_M.gguf` · [GGUF revision 6fd9d4f9](https://huggingface.co/mradermacher/Ornith-1.5-9B-uncensored-GGUF/blob/6fd9d4f96fc8efe5032032a2635898f744903d01/Ornith-1.5-9B-uncensored.Q5_K_M.gguf) · SHA-256 `7f06a0e1da5103610153d1533ea9d75ab5e688acc44aa49391377188dbf2e203`

## Matched 64K coding results

| Quant | Cache expiry | Same-PR change | Publication recovery | M3 strict / graded |
| --- | --- | --- | --- | ---: |
| Q5_K_M | Working PR, strict miss | Working PR, strict miss | Working PR, strict miss (coverage only) | 0/2 |

[Full comparison and request timings](../README.md).

## Evaluation evidence

- Q5 scored 1/2 grounded reads and 1/1 strict prescribed contribution in 92.8s, with 7,368 MiB observed.

Related models include [Ornith 1.5 9B](ornith15-9b.md) and [FlashModel Qwen3.5-9B](flashmodel-9b.md).

[All models and comparison criteria](README.md)
