# DeepHermes 3 Mistral 24B Preview

**Decision.** Both tested Q4 files exposed 32,768-token slots. Neither made a usable tool call.

## Recorded Hermes configurations

| Tested file | Observed GPU memory | Context or load outcome | Issue-write observation |
| --- | --- | --- | --- |
| `DeepHermes-3-Mistral-24B-Preview-q4.gguf` | ~12.3 GiB | `32768` despite `--ctx-size 98304` | Loaded with `-ngl 30`, q4 KV. template exposed no tool support and made no MCP call |
| `NousResearch_DeepHermes-3-Mistral-24B-Preview-Q4_K_M.gguf` | ~12.6 GiB | `32768` despite `--ctx-size 65536` | No usable tool calls |

[All models and comparison criteria](README.md)
