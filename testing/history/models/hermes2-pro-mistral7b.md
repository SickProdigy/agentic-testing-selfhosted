# Hermes 2 Pro Mistral 7B

**Decision.** The run exposed a 32,768-token window and no usable tool path. This configuration missed the 64K Hermes target.

## Recorded Hermes configurations

| Tested file | Observed GPU memory | Context or load outcome | Issue-write observation |
| --- | --- | --- | --- |
| `Hermes-2-Pro-Mistral-7B.Q8_0.gguf` | Unrecorded | `32768` despite `--ctx-size 98304` | Template exposed no tool support. did not call any tool |

[All models and comparison criteria](README.md)
