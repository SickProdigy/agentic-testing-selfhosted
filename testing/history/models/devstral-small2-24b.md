# Devstral Small 2 24B Instruct 2512

**Decision.** The Q4_0 run exhausted GPU memory at 64K. A separate Q4_K_M trial allowed wider placement and ran the coding tasks. It missed preservation checks and never completed the required publication.

## Recorded Hermes configurations

| Tested file | Observed GPU memory | Context or load outcome | Issue-write observation |
| --- | --- | --- | --- |
| `Devstral-Small-2-24B-Instruct-2512-Q4_0.gguf` | ~12.8-14.5 GiB | `65536` loaded but OOM on first task. `32768` loads but Hermes rejects it | Backend loads, but no usable Hermes Agent path on this hardware |

[All models and comparison criteria](README.md)
