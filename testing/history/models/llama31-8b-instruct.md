# Meta Llama 3.1 8B Instruct

**Decision.** Q4 and Q5 both missed the issue write. The recorded Q5 run replied with text and the tested Q4 template exposed no usable tool path.

## Recorded Hermes configurations

| Tested file | Observed GPU memory | Context or load outcome | Issue-write observation |
| --- | --- | --- | --- |
| `Meta-Llama-3.1-8B-Instruct-Q5_K_M.gguf` | ~8.0 GiB | `65536` requested | No tool use. text-only reply on first call |
| `meta-llama-3.1-8b-instruct-q4_k_m.gguf` | Unrecorded | `65536` loaded | Template exposed no tool support. did not call any tool |

[All models and comparison criteria](README.md)
