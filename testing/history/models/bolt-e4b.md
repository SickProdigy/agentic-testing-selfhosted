# NVIDIA Nemotron 3.5 Bolt E4B

NVIDIA further post-trained Google’s Gemma 4 E4B Instruct. This is separate from NVIDIA Nemotron Nano 9B v2. [Publisher checkpoint](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB).

**Assessment at the time.** Bolt fixed cache expiry and the initial clip-label bug locally. Neither reached an upstream PR. On the 64K track-note task, its final answer was an unevaluated filename search. No tool ran and the checkout stayed at the seed. The three core sessions produced zero working contributions.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `Nemotron-3.5-Bolt-E4B-Q4_K_M.gguf` | 6,180,446,624 | 5.76 | `gemma4` | 65,536 | 720 |

- `Nemotron-3.5-Bolt-E4B-Q4_K_M.gguf` · [Matching GGUF revision f42033d1](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB/blob/f42033d1f1cbbb6c01610ee05d33644e7a611f49/Nemotron-3.5-Bolt-E4B-Q4_K_M.gguf) · SHA-256 `813360d24b7a366bd376f6ad479d4064d33c00568a9ca69eee514832f31f6514`

## Matched 64K coding results

| Quant | Cache expiry | Same-PR change | Publication recovery | M3 strict / graded |
| --- | --- | --- | --- | ---: |
| Q4_K_M | Fail | Fail | Fail (coverage only) | 0/2 |

[Full comparison and request timings](../README.md).

## Evaluation evidence

- It read both tickets correctly, including a prompt that never named the forge. Each probe offered a small tool set.
- The 65,536-token plugin run offloaded 43/43 layers and reached 4,158 MiB sampled GPU use. Its first reply printed a search call as text. The checkout stayed at the seed and it produced no PR.

Related models include [Gemma 4 E4B Instruct](gemma4-e4b.md) and [Qwen3.6-27B](qwen36-27b.md).

[All models and comparison criteria](README.md)
