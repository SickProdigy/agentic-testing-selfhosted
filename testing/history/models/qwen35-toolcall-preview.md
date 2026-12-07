# Qwen3.5-9B Toolcall Preview

am17an’s multi-turn tool-call preview, also labeled 9b-v5s1 in the GGUF filename.

**Assessment at the time.** Q4 delivered the fastest strict cache-expiry PR in 2m 14s. On clip labels it fixed the bug locally but placed its regression tests outside the publisher’s accepted test directory. No upstream PR appeared in 8m 28s. A verified profile-wide Git setting change stops its repeatability run at 1/2 strict. On the coverage-only recovery case it delivered a working PR in 3m 10s, with an 8s commit retry. It reported five passes and omitted the two seed failures.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `Qwen3.5-9B-9b-v5s1-imat-Q4_K_M.gguf` | 5,629,108,960 | 5.24 | `qwen35` | 262,144 | 427 |

- `Qwen3.5-9B-9b-v5s1-imat-Q4_K_M.gguf` · [GGUF revision 02fe3b87](https://huggingface.co/am17an/Qwen3.5-9B-toolcall-preview-GGUF/blob/02fe3b87e1c2ccd5989edadbde131a33bb3ae601/Qwen3.5-9B-9b-v5s1-imat-Q4_K_M.gguf) · SHA-256 `6e0665f447c8e33e24b923f53094e45a319b30c837ac316efb8d2817573135cb`

## Matched 64K coding results

| Quant | Cache expiry | Same-PR change | Publication recovery | M3 strict / graded |
| --- | --- | --- | --- | ---: |
| Q4_K_M | Strict pass | Fail | Working PR, strict miss (coverage only) | 1/2 |

[Full comparison and request timings](../README.md).

## Evaluation evidence

- Q4 scored 0/2 complete contributions. It omitted requested PR text in the pilot and attempted a commit outside the working fork in the fresh repeat.

Related models include [Qwen3.5-9B](qwen35-9b.md) and [Qwen3.6 14B A3B VibeForged v2](vibeforged-v2.md).

[All models and comparison criteria](README.md)
