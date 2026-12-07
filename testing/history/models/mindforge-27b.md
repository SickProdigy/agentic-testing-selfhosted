# MindForge-27B

centre-for-swe post-trained Qwen3.6-27B. SickProdigy converted the checkpoint to IQ3_S. [Publisher checkpoint](https://huggingface.co/centre-for-swe/MindForge-27B/tree/7b071d483456d72714be2fca732da7356fb18ffa).

**Assessment at the time.** Retain for multi-file fixes and follow-ups. Its tested patches are stronger evidence than its summaries, which have contained factual errors.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `MindForge-27B-IQ3_S.gguf` | 12,619,862,304 | 11.75 | `qwen35` | 262,144 | 755 |

- `MindForge-27B-IQ3_S.gguf` · [GGUF revision 3d5794d5](https://huggingface.co/sickprodigy/MindForge-27B-GGUF/blob/3d5794d51b387a549eaa8df0e3d79083dc8c34da/MindForge-27B-IQ3_S.gguf) · SHA-256 `6f4b21f47dad166151283775c30ea3f320e189515909b63f1421ebeb0ac392ab`

## Matched 64K coding results

| Quant | Cache expiry | Same-PR change | Publication recovery | M3 strict / graded |
| --- | --- | --- | --- | ---: |
| IQ3_S | Working PR, strict miss | Working PR, strict miss | Working PR, strict miss (coverage only) | 0/2 |

[Full comparison and request timings](../README.md).

## Evaluation evidence

- Passed the journal and release-listing projects with a 512-token reasoning budget per step, recovered from a publication error and advanced both original PRs. The playlist pass needed extended time.
- First plugin PR in 25m 50s. The final head passed 90 project tests and nine independent checks.
- The cache PR passed all five hidden checks. The final answer misdescribed when the original zero-lifetime entry expired.
- At 65,536 context the backend offloaded 65/65 layers. Highest sampled device use during the admission task was 13,724 MiB.

Related models include [Qwen3.6-27B](qwen36-27b.md) and [Qwen3.5-9B](qwen35-9b.md).

[All models and comparison criteria](README.md)

In the expanded 64K comparison it delivered both clip-label revisions on the same PR, passing 4/4 and 7/7 hidden cases. Its follow-up reported six passing tests and omitted the required breakdown on the seed. This was its second strict miss in two sessions, despite two working contributions. Further core coverage is descriptive. [Matched coverage and timings](../README.md)
