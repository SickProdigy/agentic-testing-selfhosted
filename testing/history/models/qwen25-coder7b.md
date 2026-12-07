# Qwen2.5 Coder 7B Instruct

**Decision.** The issue request remained incomplete after three long model calls. The Q8 file was retired.

## Recorded Hermes configurations

| Tested file | Observed GPU memory | Context or load outcome | Issue-write observation |
| --- | --- | --- | --- |
| `qwen2.5-coder-7b-instruct-q8_0.gguf` | ~8.8 GiB | `65536` requested | No confirmed MCP completion. three long model calls, then Hermes shut down |

[All models and comparison criteria](README.md)
