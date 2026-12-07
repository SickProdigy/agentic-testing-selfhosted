# Hermes 4 14B

**Decision.** Q4 and Q5 could search repositories. Missing issue fields, repeated calls and the 40,960-token context limited the tested profiles.

## Recorded Hermes configurations

| Tested file | Observed GPU memory | Context or load outcome | Issue-write observation |
| --- | --- | --- | --- |
| `NousResearch_Hermes-4-14B-Q4_K_M.gguf` | ~11.9 GiB | `40960`. `65536` requested, plus repeated loading/overflow instability | Repo search worked. minimal write looped on malformed issue-write args |
| `NousResearch_Hermes-4-14B-Q5_K_M.gguf` | ~15.8 GiB | `40960`. `65536` requested triggers training-context overflow warning | Repo search worked. minimal write looped on bad tool strategy |

[All models and comparison criteria](README.md)
