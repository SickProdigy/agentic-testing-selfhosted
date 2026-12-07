# Qwen3.5 14B A3B Claude Opus Reasoning Distilled 4.6

**Decision.** An older run eventually succeeded. Repeated tool errors and unreliable issue writes in later runs made the smaller working forge comparisons preferable.

## Recorded Hermes configurations

| Tested file | Observed GPU memory | Context or load outcome | Issue-write observation |
| --- | --- | --- | --- |
| `Qwen3.5-14B-A3B-Claude-Opus-Reasoning-Distilled-4.6-MXFP4_MOE.gguf` | ~8.9-9.2 GiB | `65536` loaded in current test. Hermes metadata guessed higher | Tool support exposed, but write reliability is weak and it drifts after repeated tool failures |

[All models and comparison criteria](README.md)
