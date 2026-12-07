# NousCoder 14B

**Decision.** Repository reads worked at the lower precisions. None of the three quants completed the guided issue write.

## Recorded Hermes configurations

| Tested file | Observed GPU memory | Context or load outcome | Issue-write observation |
| --- | --- | --- | --- |
| `NousResearch_NousCoder-14B-Q4_K_M.gguf` | ~14.4 GiB | `65536` worked. `81920` train max. `98304` OOM with q8 KV | Repo search and reads worked |
| `NousResearch_NousCoder-14B-Q5_K_M.gguf` | ~14.8 GiB | Unrecorded | Repo search worked |
| `NousResearch_NousCoder-14B-Q6_K.gguf` | ~14.1 GiB | `65536` requested. repeated loading instability before settling | Minimal write looped on bad issue-write args after warmup 503s |

[All models and comparison criteria](README.md)
