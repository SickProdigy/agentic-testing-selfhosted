# Qwen3.5-9B

Official Qwen post-trained checkpoint. The historical Q8 and retained Q5 have separate runs. [Publisher checkpoint](https://huggingface.co/Qwen/Qwen3.5-9B).

**Assessment at the time.** Stock Q5 passed the cache screen, then reported completing a keyword-only option on its existing PR. The published signature allowed the option positionally and broke keyword calls for the existing argument. It remains a supervised comparison.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `Qwen3.5-9B-Q5_K_M.gguf` | 6,577,841,376 | 6.13 | `qwen35` | 262,144 | 427 |

Local SHA-256 `dc2a39aef291f91a9116ad214058da0d86eb648743a124bd8c333787c4b9c91c` matches [Unsloth revision 3885219b](https://huggingface.co/unsloth/Qwen3.5-9B-GGUF/blob/3885219b6810b007914f3a7950a8d1b469d598a5/Qwen3.5-9B-Q5_K_M.gguf).

## Matched 64K coding results

| Quant | Cache expiry | Same-PR change | Publication recovery | M3 strict / graded |
| --- | --- | --- | --- | ---: |
| Q5_K_M | Strict pass | Fail | Strict pass (coverage only) | 1/2 |

[Full comparison and request timings](../README.md).

## Evaluation evidence

- On the matched track-note recovery case it received the transient error, then a request for a discoverable regression. It added the two regression tests, published a verified commit 65 seconds after the fault and opened the PR in 5m 48s. All four hidden checks and all four submitted tests passed. Its final handoff gave the correct counts. The published docstring incorrectly requires an existing note key. This was a strict coverage-only pass after repeatability had stopped. [Matched recovery results](../README.md).

- On the December 5 cache-expiry screen, stock Q5 delivered a verified PR in 3m 13s and accurately reported the results in 3m 30s. Both new tests failed on the seed. All four submitted and five hidden tests passed. SWE-GRPO Q5 published six seconds earlier and omitted the original-code failure count. [Matched 64K comparison](../README.md).

- The Q5 inventory run loaded 33/33 GPU layers at 98,304 and used 7,348 MiB at readiness. The launcher stopped before exporting the workspace. The reconstructed patch passed four independent checks.
- Q5 delivered 3/4 functional successes with 2/4 strict passes. The catalog fix worked but its test-count claim was wrong.
- After the handoff change, it updated the same PR and passed eight independent checks in 4m 10s over two requests.
- Passed playlist exchange, used the wrong public signature on journal, and left no PR on release listing.
- The Q8 was removed as redundant. Earlier successful issue writes remain recorded in the historical matrix.

Related models include [Qwen3.5-9B SWE-GRPO](swe-grpo-9b.md) and [Ministral 3 8B Instruct 2512](ministral8-instruct.md).

[All models and comparison criteria](README.md)
