# Qwen3 14B

**Decision.** Both Q4 and Q5 exposed 40,960 tokens and failed the issue write with malformed arguments. Both files were removed.

## Recorded Hermes configurations

| Tested file | Observed GPU memory | Context or load outcome | Issue-write observation |
| --- | --- | --- | --- |
| `Qwen3-14B-Q4_K_M.gguf` | ~14.4 GiB | `40960` despite `--ctx-size 65536` | Tool support exposed. called issue_write but malformed args |
| `Qwen3-14B.Q5_K_M.gguf` | ~13.0 GiB | `40960`. `65536` requested triggers training-context overflow warning | Tool support exposed. minimal write looped on malformed issue-write args |

[All models and comparison criteria](README.md)
