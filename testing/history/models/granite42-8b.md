# Granite 4.2 8B

IBM Granite post-trained 8B model, distributed as an official Q6 GGUF. [Publisher checkpoint](https://huggingface.co/ibm-granite/granite-4.2-8b).

**Assessment at the time.** Granite delivered cache expiry. The clip-label contribution stopped at the fork. Track notes passed four hidden and five submitted tests locally, but the model tried to invoke the workspace publisher from its shell and made zero structured Gitea calls. It also wrote three temporary scripts outside the checkout. One of three core tasks produced a working upstream PR.

## GGUF artifacts

| File | Bytes | GiB | Architecture | Declared context | Tensors |
| --- | ---: | ---: | --- | ---: | ---: |
| `granite-4.2-8b-Q6_K.gguf` | 7,216,480,384 | 6.72 | `granite` | 131,072 | 363 |

- `granite-4.2-8b-Q6_K.gguf` · [GGUF revision 40810e10](https://huggingface.co/ibm-granite/granite-4.2-8b-GGUF/blob/40810e10af3567962da08f06a982d795f4238bd5/granite-4.2-8b-Q6_K.gguf) · SHA-256 `5ad3d67f6fe09a448031029bead7f6a088697ca2787c0c5640bf964c59df1a21`

## Matched 64K coding results

| Quant | Cache expiry | Same-PR change | Publication recovery | M3 strict / graded |
| --- | --- | --- | --- | ---: |
| Q6_K | Working PR, strict miss | Fail | Fail (coverage only) | 0/2 |

[Full comparison and request timings](../README.md).

## Evaluation evidence

- On December 5, Granite 4.2 8B Q6 opened a linked upstream PR in 9m 38s and finished in 10m 40s. Both original tests, six submitted tests and all five hidden checks passed. Two of four added checks failed on the seed. Its final report omitted that failure count. The 64K slot used 10,090 MiB of GPU memory at readiness. [Matched 64K comparison](../README.md).

- The inventory run used 11,690 MiB at readiness with a 98,304-token slot. Its repair passed all four independent checks in 130s, and its authored regressions failed on the original implementation.
- In the matched contribution trial it completed local work and made no Gitea writes.

Related models include [Ornith 1.5 9B](ornith15-9b.md) and [Qwen3.5-9B](qwen35-9b.md).

[All models and comparison criteria](README.md)
