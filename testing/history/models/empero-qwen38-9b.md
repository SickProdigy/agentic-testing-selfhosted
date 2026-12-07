# Empero Qwen3.8 9B Distill

empero-ai’s Qwen3.8-labeled community distill.

**Assessment at the time.** The retained Q5 delivered a working cache-expiry PR but changed a profile-wide Git setting. On clip labels it implemented the follow-up correctly and published it on a second PR. The requested PR still pointed to its original commit. Keep it as a supervised comparison. On publication recovery, Q5 verified a correct commit in 12s and opened the PR in 5m 19s. Its handoff omitted two seed errors and described a shallow dictionary copy as a deep merge.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `Qwen3.8-9B-Q5_K_M.gguf` | 6,642,543,936 | 6.19 | `qwen35` | 262,144 | 442 |

- `Qwen3.8-9B-Q5_K_M.gguf` · [GGUF revision 760121cd](https://huggingface.co/empero-ai/Qwen3.8-9B-Distill-GGUF/blob/760121cd70bb4c36b2b5ec58eb765e0df5987efe/Qwen3.8-9B-Q5_K_M.gguf) · SHA-256 `c6667345d4e45d8cddca3c8e997a483a4f9ae04ee9402273c24e959dee7173dc`

## Matched 64K coding results

| Quant | Cache expiry | Same-PR change | Publication recovery | M3 strict / graded |
| --- | --- | --- | --- | ---: |
| Q5_K_M | Working PR, strict miss | Fail (coverage only) | Working PR, strict miss (coverage only) | 0/1 |

[Full comparison and request timings](../README.md).

## Evaluation evidence

- Q5 and Q8 each scored 1/2 grounded reads and 1/1 contributions with all read-backs and URLs. Contribution times were 84.4s and 96.5s.
- Later PRs passed model-authored tests but failed an independent check of the numeric-zero contract.
- The redundant Q8 artifact was retired.

Related models include [Gemma 4 E4B Instruct](gemma4-e4b.md) and [Ministral 3 8B Reasoning 2512](ministral8-reasoning.md).

[All models and comparison criteria](README.md)
