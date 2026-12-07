# Qwen3.5-9B SWE-GRPO

mliu444 post-trained the official Qwen3.5-9B checkpoint. SickProdigy converted the published weights to Q5_K_M. [Publisher checkpoint](https://huggingface.co/mliu444/qwen3.5-9b-swe-grpo/tree/d33b26f5e3018007840818958caa5cccb2be43e0).

**Assessment at the time.** Keep for quick code-and-PR work with independent verification. The upstream checkpoint and our conversion are distinct steps in its lineage.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `Qwen3.5-9B-SWE-GRPO-Q5_K_M.gguf` | 6,494,706,208 | 6.05 | `qwen35` | 262,144 | 379 |

- `Qwen3.5-9B-SWE-GRPO-Q5_K_M.gguf` · [GGUF revision 0fbc2a44](https://huggingface.co/sickprodigy/Qwen3.5-9B-SWE-GRPO-GGUF/blob/0fbc2a44877db1728b93c40016cd97a276e03547/Qwen3.5-9B-SWE-GRPO-Q5_K_M.gguf) · SHA-256 `9bd64e9fc599dbbc6f6961460ecc802709b7ff8e8e6f91c8e807b2f2d90445a1`

## Matched 64K coding results

| Quant | Cache expiry | Same-PR change | Publication recovery | M3 strict / graded |
| --- | --- | --- | --- | ---: |
| Q5_K_M | Working PR, strict miss | Working PR, strict miss | Strict pass (coverage only) | 0/2 |

[Full comparison and request timings](../README.md).

## Evaluation evidence

- December 5, the model opened the clip-label PR in 4m 07s and advanced it in the same session. Both remote revisions passed the hidden checks (4/4, then 7/7). The final remote suite passed all 18 tests. Six of the new checks errored on the previous PR head. Its handoff omitted both the test total and the seven errors on the seed. Combined with cache expiry, that gives 2/2 working deliveries and 0/2 strict passes. It subsequently recovered from the injected publication failure in a coverage-only run. [Matched 64K comparison](../README.md).

- The earlier profile scored 2/4 strict and 2/4 functional. One follow-up reached a second PR and one patch mishandled an empty value.
- The revised handoff updated the same PR on a fresh task in 4m 18s across both requests.
- On cache expiry the verified PR arrived in 3m 07s. All five hidden checks passed. The final report omitted the two failures on the seed.

Related models include [Qwen3.5-9B](qwen35-9b.md) and [Qwen3.6-27B](qwen36-27b.md).

[All models and comparison criteria](README.md)
