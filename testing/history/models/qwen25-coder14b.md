# Qwen2.5 Coder 14B Instruct

**Decision.** Q4 gave no tool call for the issue-create request. Q6 also had loading instability and little free GPU memory.

## Recorded Hermes configurations

| Tested file | Observed GPU memory | Context or load outcome | Issue-write observation |
| --- | --- | --- | --- |
| `qwen2.5-coder-14b-instruct-q4_k_m.gguf` | Unrecorded | `65536` loaded | Did not call any tool for explicit issue-create prompt |
| `qwen2.5-coder-14b-instruct-q6_k.gguf` | ~15.2 GiB | `65536` requested. repeated loading instability | No tool use. text-only reply after repeated 503 loading failures |

[All models and comparison criteria](README.md)
