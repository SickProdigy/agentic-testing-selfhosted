# Mellum 2.1 12B A2.5B Instruct

JetBrains instruction-tuned mixture-of-experts model. [Publisher checkpoint](https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct).

**Assessment at the time.** The retained Instruct Q6 produced zero working PRs on the three matched 64K core tasks. It fixed track notes locally in 1m 24s and passed four hidden checks. It ran only the existing tests, made no Gitea calls and left the requested publication unaddressed.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `Mellum2.1-12B-A2.5B-Instruct-Q6_K.gguf` | 10,879,833,184 | 10.13 | `mellum` | 131,072 | 339 |

- `Mellum2.1-12B-A2.5B-Instruct-Q6_K.gguf` · [GGUF revision a7b59537](https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct-GGUF/blob/a7b59537ac5f9405d641b1dbef6ba3a6ba8c0ab1/Mellum2.1-12B-A2.5B-Instruct-Q6_K.gguf) · SHA-256 `6bbaf390b6891acaa36a94accfb0dc5881e4560cdd3a0cdc4ab1de07ffd636ee`

## Matched 64K coding results

| Quant | Cache expiry | Same-PR change | Publication recovery | M3 strict / graded |
| --- | --- | --- | --- | ---: |
| Q6_K | Fail | Fail (coverage only) | Fail (coverage only) | 0/1 |

[Full comparison and request timings](../README.md).

## Evaluation evidence

- Three dependent tasks took 3.90 coding minutes and the project tests exited successfully. The independent Nicotine+ runtime check found that the handler still behaved incorrectly.
- The official Q6 GGUF has a declared 131,072-token context. The admission record identifies its source checkpoint and artifact.

Related models include [Mellum 2.1 12B A2.5B Thinking](mellum21-thinking.md) and [MiMo V2.6 Distill Qwen 9B](mimo-distill-9b.md).

[All models and comparison criteria](README.md)
