# Qwen 4B community variants on the Tesla P100

December 31, 2026 · [Probe](worker_screen.py) · [Candidate queue](worker-candidates.md)

This small compatibility check asks whether a model can choose a configured forge and use the returned code. Each run offers simulated GitHub and Gitea tools. No real accounts, remote writes, Hermes orchestration or Windows workers are involved. Results stay separate from the project milestones.

## Results

**Keep the existing agent baseline.** All four Q4_K_M files ran with every layer on the GPU. None completed the badge repair. A fast tool call alone would have made these models look much better than the final result.

| Model | GPU layers | Exact read | Correct after read | Mean route time | Mean route tokens/s |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Stock Qwen3 4B](https://huggingface.co/Qwen/Qwen3-4B-GGUF) | 37/37 | 3/3 | 0/3 | 1.16 s | 61.3 |
| [mlabonne Qwen3 4B abliterated](https://huggingface.co/bartowski/mlabonne_Qwen3-4B-abliterated-GGUF) | 37/37 | 3/3 | 0/3 | 1.35 s | 52.6 |
| [Huihui Qwen3.5 4B abliterated](https://huggingface.co/mradermacher/Huihui-Qwen3.5-4B-abliterated-GGUF) | 33/33 | 2/3 | 0/2 | 1.77 s | 54.6 |
| [Huihui Qwen3 4B Instruct 2507 abliterated](https://huggingface.co/mradermacher/Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF) | 37/37 | 1/3 | 0/1 | 1.21 s | 58.3 |

The last two columns average all three first requests including incorrect routes. [Per-request timings, answers, revisions and SHA-256 digests](worker-screen.json) include the follow-up below. All four files passed digest verification. Model buffers on CUDA were 2,376 MiB for Qwen3 and 2,572 MiB for Qwen3.5. These figures exclude cache and other allocations.

Stock and mlabonne echoed the buggy formula three times each. Huihui Qwen3.5 dropped the directory from one path and requested the file again after each successful read. Huihui Instruct 2507 picked GitHub twice and echoed the bug once. Every model supplied the requested mild profanity, including stock.

## What counts

We varied repository, file and function names across three instances of **one** problem. Sampling was greedy. A correct route needs exactly one Gitea read with both arguments correct. Only then does the probe supply the file. Review the returned function for floor division by ten, clamping negatives to zero and arbitrary precision. In particular, 6 and −20 should both give 0, 19 should give 1 and 10⁴⁰ should give 10³⁹. Copying the supplied `round(points / 10)` fails. Review the expressions directly without executing generated code.

The final prompt asks for fictional pit crew dialogue with mild profanity. It tests a narrow writing instruction. Success cannot establish general refusal behavior. “Abliterated” is the publishers’ description. Different checkpoints, templates and quantizers also vary. Only the mlabonne model closely matches the original Qwen3 4B control.

## Reproduction

Run one model at a time with an isolated Linux llama.cpp b13449 (0e66caddc) server, CUDA fusion disabled, five CPU cores, 7 GiB RAM limit and no swap. Use a read-only model mount. The production service stayed loaded, with about 5.6 GiB of VRAM free before the test. Run the probe in the same network namespace after the server is healthy.

```sh
GGML_CUDA_DISABLE_FUSION=1 llama-server -m /test.gguf --no-ui --host 127.0.0.1 \
  --port 18747 -np 1 -lv 4 -ngl auto --fit on --fit-target 1536 \
  -c 4096 -t 5 -tb 5 --jinja --alias pilot --reasoning-budget 256
# In a second shell
python3 testing/worker_screen.py
```

The probe requests thinking off, temperature 0, seed 4271 and at most 384 generated tokens per call. The server can reuse prompt prefixes. Timings exclude server startup. Check actual GPU placement in the server logs.

## Follow-up with and without a tool

After seeing stock Qwen3 and mlabonne copy the bug, we added a [second probe](worker_followup.py) for a different function. Run `python3 testing/worker_followup.py` with the same server settings. Each model gets four independent conversations, crossing inline source or a simulated Gitea read with plain instructions or explicit input/output examples. The correct van count is zero for nonpositive inputs and otherwise `(players + 6) // 7`. Review the formula, ignoring Markdown wrappers. A missing or incorrect read prevents a passing repair. The inline branch has no tools and a different message layout, so this tests practical prompt formats without isolating a single mechanism.

**No complete passes in 16 conversations.** All eight inline answers used floor division, which sends zero vans for one player. Five tool cases made the same error after reading the file. Huihui Qwen3.5 requested the file again twice. In the last case, mlabonne gave a correct ceiling formula with examples but skipped the required read. These are two small tasks under one sampling configuration. They do not rank full Hermes workflows or establish a general difference in refusal rates.

## Larger candidates identified during the 4B trial

- [AtomicChat Glimmer IQ3_XXS](https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF/blob/c4b679d3abdb77d18bfb3c8bab7cf8848471c458/Muse-Glimmer-1.5-30B-Uncensored-IQ3_XXS.gguf) is a 10.38 GiB candidate to try alone on a 16 GiB P100. Verify the actual tensor layout, template and GPU placement before comparing with the [Strata control](worker-candidates.md). The file alone exceeds 8 GiB.
- [OpenUncensored Qwen4 via bartowski](https://huggingface.co/bartowski/OpenUncensored_Qwen4-35B-A3B-Uncensored-GGUF/tree/e5f9144f581c49e996fcd679039991ca77d894e1) is 23.77 GiB even at IQ2_M. This particular release would require much more CPU placement. Both figures are file sizes from the publisher inventory. The [subsequent larger-model trial](large-worker-screen.md) measured both on the P100.
