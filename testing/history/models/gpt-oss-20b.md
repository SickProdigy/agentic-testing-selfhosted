# gpt-oss-20b

OpenAI open-weight model distributed in MXFP4. [Publisher checkpoint](https://huggingface.co/openai/gpt-oss-20b).

**Assessment at the time.** MXFP4 delivered its first working PR on the matched 64K profile during publication recovery. It confirmed the retry in 23 seconds and opened a PR in 2m 31s. Its handoff omitted the two submitted passes and one seed error. The cache and same-PR sessions recorded five and four output-format errors, respectively. The recovery backend logged zero of those errors. One working delivery across three cases supports supervised comparison.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `gpt-oss-20b-MXFP4.gguf` | 12,109,566,624 | 11.28 | `gpt-oss` | 131,072 | 459 |

- `gpt-oss-20b-MXFP4.gguf` · [GGUF revision 41e8a94d](https://huggingface.co/ggml-org/gpt-oss-20b-GGUF/blob/41e8a94d15d62070b36cf4553a0250717ecf46b8/gpt-oss-20b-MXFP4.gguf) · SHA-256 `27cd6c432c7672cb812a92f611cf3ba7bbc35928262bb1e1253ff4ee6ae35901`

## Matched 64K coding results

| Quant | Cache expiry | Same-PR change | Publication recovery | M3 strict / graded |
| --- | --- | --- | --- | ---: |
| MXFP4 | Fail | Fail | Working PR, strict miss (coverage only) | 0/2 |

[Full comparison and request timings](../README.md).

## Evaluation evidence

- On the December 5 cache-expiry screen, MXFP4 loaded at 65,536 context using 11,908 MiB of GPU memory. Its local fix passed all five hidden checks. The fork branch remained at the seed revision and the upstream had zero tickets or PRs. The server rejected generated output five times with the expected-format parser error, and Hermes reported an incomplete turn after 6m 49s. [Matched 64K screen and other models](../README.md).

- At 98,304 the patched backend loaded 25/25 GPU layers and used 12,220 MiB at readiness. The structured tool round trip and all four local inventory checks passed.
- It fixed release ordering locally and created a personal fork and branch. The run timed out with no new regression or published change.
- An earlier prescribed contribution and all read-backs passed.

Related models include [Qwen3.5-9B](qwen35-9b.md) and [Qwen3.6 14B A3B FableVibes](fablevibes.md).

[All models and comparison criteria](README.md)
