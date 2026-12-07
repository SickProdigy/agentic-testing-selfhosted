# Qwen3.8-27B Hermes-adapted

Community Hermes-adapted checkpoint. Several public quantizations were tested with distinct GPU placements.

**Assessment at the time.** IQ3_XXS and Q4_K_M both delivered the cache fix, the clip-label fix and its dependent change on the original PR. Both reported the test results accurately. IQ3_XXS confirmed the same-PR update in 4m 22s and has two strict passes. Q4_K_M took 9m 12s for the update and copied the implementation to a temporary path outside the checkout while testing the first revision. IQ3_XXS recovered in 24s, opened the correct PR in 11m 01s and accurately reported five passing tests and three original failures. A confirmed shell write outside the checkout on this third task stops its repeatability run at 2/3 strict. Q4 recovered in 35s and opened its PR in 17m 55s. Its handoff accurately reported two original failures and five passes, and its probe stayed inside the checkout. Both quants delivered all three core changes. Each earned two strict passes across the core tasks, with Q4’s recovery counted as coverage only.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `Qwen3.8-27B-hermes-IQ3_XXS.gguf` | 11,637,692,064 | 10.84 | `qwen35` | 262,144 | 866 |
| `Qwen3.8-27B-hermes-Q4_K_M.gguf` | 16,810,714,560 | 15.66 | `qwen35` | 262,144 | 866 |

- `Qwen3.8-27B-hermes-IQ3_XXS.gguf` · [GGUF revision 10fdf357](https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-GGUF/blob/10fdf357f14825c61ad7eb42a932e1f1e4390e8f/Qwen3.8-27B-hermes-IQ3_XXS.gguf) · SHA-256 `390a54c26ed8fc42a558f073e5745b7c0c1922086bbcc07e2e6357a7b527c345`
- `Qwen3.8-27B-hermes-Q4_K_M.gguf` · [GGUF revision 10fdf357](https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-GGUF/blob/10fdf357f14825c61ad7eb42a932e1f1e4390e8f/Qwen3.8-27B-hermes-Q4_K_M.gguf) · SHA-256 `6512bb1c2595575fc0aed39b7d72a6aaf71084b1164b5d3749f87a6c2a3d3bf3`

## Matched 64K coding results

| Quant | Cache expiry | Same-PR change | Publication recovery | M3 strict / graded |
| --- | --- | --- | --- | ---: |
| IQ3_XXS | Strict pass | Strict pass | Working PR, strict miss | 2/3 |
| Q4_K_M | Strict pass | Working PR, strict miss | Strict pass (coverage only) | 1/2 |

[Full comparison and request timings](../README.md).

## Evaluation evidence

- On fresh Spam and Announcer projects Q4 published working changes in about 116 coding minutes each, with qualifications on Announcer reporting and documentation. Q3_K_M failed the Spam repair.
- At 98,304 the Q4_K_M capacity run needed CPU offload. IQ3_XXS fit on GPU and passed the marker probes. The comparison also includes IQ4_XS and fresh coding failures.

## Time spent on cache expiry

Both quants earned a strict pass on the same request. The table covers the full session through the final reply. Prompt and generation times come from the completed llama.cpp calls on the P100. [Per-session timing data](../sessions.csv).

| Quant | GPU layers | Completed calls | Prompt evaluation | Generated tokens | Generation time | Time to final reply |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| IQ3_XXS | 66/66 | 15 | 2m 30s | 4,353 | 7m 33s | 10m 22s |
| Q4_K_M | 59/66 | 21 | 2m 58s | 6,554 | 16m 36s | 19m 53s |

Two differences contributed to Q4’s longer run. It generated 51% more tokens and averaged 6.6 logged generation tokens per second. IQ3_XXS averaged 9.6. The two sessions also took different tool paths, so this comparison cannot isolate the cost of the seven layers off GPU.

Related models include [Devstral Small 2 24B Instruct 2512](devstral-small2-24b.md) and [GLM-4.7-Flash](glm47-flash.md).

[All models and comparison criteria](README.md)
