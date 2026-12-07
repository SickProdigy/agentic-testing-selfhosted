# Qwen3.5-4B two-update adapter

**Configuration.** Two-update adapter with a matched Q6 export.

**Decision.** The two-update export matched the base on 3/3 short tool-history checks and missed the same two exact-output marker checks. Preserve the stock model as the control.

## Evidence

- [Separate fixed-step 16 pilot](qwen35-4b-step16.md)

[All models and comparison criteria](README.md)
