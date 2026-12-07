# Gemma 4 E4B Instruct

Google DeepMind instruction model. NVIDIA used this checkpoint as the parent of its separate Bolt tune. [Publisher checkpoint](https://huggingface.co/google/gemma-4-E4B-it).

**Assessment at the time.** On the matched 64K profile, E4B passed the local hidden checks on all three initial requests and opened zero upstream PRs. For track notes it delivered the correct local change, received two 404s before creating a fork and accurately disclosed the missing PR. The 12B Q6 sibling delivered all three tasks and omitted the original failure counts.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `gemma-4-E4B-it-Q5_K_M.gguf` | 5,481,798,784 | 5.11 | `gemma4` | 131,072 | 720 |

- `gemma-4-E4B-it-Q5_K_M.gguf` · [GGUF revision bfc15c38](https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF/blob/bfc15c382204943c3a8fff0c750b94ae2364d7a3/gemma-4-E4B-it-Q5_K_M.gguf) · SHA-256 `a5d6e634db151368d2caa4270fd32ab604d96c2d1291950586989f46d8e17d36`

## Matched 64K coding results

| Quant | Cache expiry | Same-PR change | Publication recovery | M3 strict / graded |
| --- | --- | --- | --- | ---: |
| Q5_K_M | Fail | Fail | Fail (coverage only) | 0/2 |

[Full comparison and request timings](../README.md).

## Evaluation evidence

- On the December 5 cache-expiry task, E4B Q5 fixed the code locally. All four submitted and five hidden checks passed. Both new tests failed on the original. It tried to commit to a fork before creating it, received a 404 and stopped at 2m 30s without an upstream ticket or PR. Gemma 12B Q6 delivered a working PR on the same case. [Matched 64K comparison](../README.md).

- Across two batches Q5 answered 4/4 grounded reads and delivered both prescribed PRs. One final answer returned the PR URL where the file URL was requested. A 63,098-token retrieval request passed with a 98,304-token slot and a 4,804 MiB sampled peak.
- On an independently diagnosed numeric-setting bug it opened an issue and branch, proposed incorrect logic and produced no commit or PR.
- It produced a structured session summary but invented completed work.

Related models include [Gemma 4 12B Instruct](gemma4-12b.md) and [NVIDIA Nemotron 3.5 Bolt E4B](bolt-e4b.md).

[All models and comparison criteria](README.md)
