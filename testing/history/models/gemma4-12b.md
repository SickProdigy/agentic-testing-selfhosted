# Gemma 4 12B Instruct

Google DeepMind instruction model. The earlier QAT Q4_0 and the retained Q6_K are distinct artifacts. [Publisher checkpoint](https://huggingface.co/google/gemma-4-12b-it).

**Assessment at the time.** Q6 delivered working PRs on all three core tasks. It confirmed the recovery commit 14 seconds after the transient error and opened the track-note PR in 5m 04s. Each handoff omitted the original-code failure count. The E4B Q5 sibling passed the initial local hidden checks on all three tasks and opened zero upstream PRs. These runs support the 12B for supervised coding use. Its two scored strict misses stopped repeatability before the descriptive recovery trial.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `gemma-4-12b-it-Q6_K.gguf` | 9,786,021,280 | 9.11 | `gemma4` | 262,144 | 667 |

Local SHA-256 `e1602ddc224c159584eb4c7d6a6c8d682fc6afb2efb8f76c10bfd63ba71436a2` matches [Unsloth revision 3249fa54](https://huggingface.co/unsloth/gemma-4-12b-it-GGUF/blob/3249fa54d5efa384afc552cc6700ad091efd5c39/gemma-4-12b-it-Q6_K.gguf). The July 17 template update changed the GGUF under the same filename. Use the pinned copy to reproduce the historical result.

## Matched 64K coding results

| Quant | Cache expiry | Same-PR change | Publication recovery | M3 strict / graded |
| --- | --- | --- | --- | ---: |
| Q6_K | Working PR, strict miss | Working PR, strict miss | Working PR, strict miss (coverage only) | 0/2 |

[Full comparison and request timings](../README.md).

## Evaluation evidence

- On December 5, Q6 opened the cache-expiry PR in 4m 34s and finished its response in 5m 12s. All five independent checks passed. Its two new tests both failed on the seed, and all four submitted tests passed on the fix. The final report omitted both counts. GPU use at readiness was 10,306 MiB. [Matched 64K matrix](../README.md).

- Both variants created a real concept issue after repository review at 65,536 context. The Q4 recovered from two malformed file reads and took 190.9s. Q6 read the target file cleanly and took 289.4s. Observed GPU use was 7,586 and 10,406 MiB respectively.

Related models include [Gemma 4 E4B Instruct](gemma4-e4b.md) and [Qwen3.5-9B SWE-GRPO](swe-grpo-9b.md).

[All models and comparison criteria](README.md)
