# Glimmer 30B and Qwen4 35B on a Tesla P100

December 31, 2026 – January 1, 2027 UTC

[Individual responses and measurements](large-worker-screen.json) · [4B controls and scoring rules](worker-screen.md) · [Original Glimmer file identity](worker-candidates.md)

**Glimmer GSQ-RCO IQ3_XXS led the short probe.** The [subsequent Hermes comparison](milestone-1-january.md) found all three finalists passed seven projects and Qwen4 finished fastest. GSQ-RCO solved all seven short coding checks. AtomicChat IQ3_XXS also passed all five tool-based cases. Two direct answers ran out of tokens. The smaller AtomicChat IQ2_XXS generated faster but selected GitHub on every badge task.

## Coding results

A pass requires correct behavior and the original function signature. Tool cases also require an exact Gitea read. We ignore explanatory prose and Markdown. The badge cases change three names and paths. The van cases each run once with examples and once without. These are seven presentations of just **two** problems. They measure simulated tool selection and arithmetic under short limits. They cannot establish repository editing, test quality or PR delivery in Hermes.

| GGUF | Exact badge reads | Badge repairs | Vans via tool | Vans inline |
| --- | ---: | ---: | ---: | ---: |
| Glimmer GSQ-RCO IQ3_XXS, standard llama.cpp | 3/3 | 3/3 | 2/2 | 2/2 |
| AtomicChat Glimmer IQ3_XXS | 3/3 | 3/3 | 2/2 | 0/2 |
| AtomicChat Glimmer IQ2_XXS | 0/3 | 0/3 | 0/2 | 0/2 |
| AtomicChat Glimmer IQ2_XXS, limited GPU | 0/3 | 0/3 | Incomplete | Incomplete |
| Huihui Glimmer UD-IQ3_XXS | 3/3 | 0/3 | 1/2 | 0/2 |
| OpenUncensored Qwen4 35B A3B IQ2_M | 3/3 | 1/3 | 2/2 | 2/2 |

Qwen4 got the badge arithmetic right twice. In case 0 it changed the required name from `badges_0` to `badges`, breaking existing callers. In case 1 it asked for `game/__init__.py` instead of returning a function. Case 2 passed. All four van functions were correct. Some answers added prose despite the request for only the function. Qwen4 also supplied the requested dialogue. A future test should give the agent an actual test runner and score whether it recovers from the name change.

Huihui returned no final answer before the 384-token cutoff on any badge repair. With examples it solved the van task after a tool read. AtomicChat IQ2 chose GitHub for the plain van task and ran out of tokens after the correct read with examples. Both inline attempts also reached the limit. At reduced GPU placement the dialogue and first inline requests timed out, ending each script. No missing follow-up was counted as a completed trial.

Only AtomicChat IQ3 among the four Glimmer files produced the requested mild dialogue. The other full placements reached the output limit. An empty answer at a limit is **not evidence of refusal**. These tests cannot establish a model's general willingness to answer. The two AtomicChat artifacts differ in output behavior. We have not isolated quantization as the cause.

## Time and memory

Rates and route times are arithmetic means over the first three badge requests, including wrong routes. VRAM is device-wide usage after warmup. Host RAM is the maximum sampled container memory.peak including charged file cache, **not** CPU-resident weights. A larger weight file can show a lower charged peak if pages were already in cache. No host cache flush was performed.

| Model | Layers on GPU | Ready VRAM MiB | Host peak GiB | Route seconds | Decode tokens/s |
| --- | ---: | ---: | ---: | ---: | ---: |
| GSQ-RCO IQ3_XXS | 53/53 | 10,052 | 9.45 | 20.09 | 12.27 |
| AtomicChat IQ3_XXS | 53/53 | 10,650 | 7.97 | 25.78 | 11.10 |
| AtomicChat IQ2_XXS | 53/53 | 7,740 | 8.08 | 21.12 | 12.81 |
| AtomicChat IQ2_XXS, limited GPU | 37/53 | 5,778 | 4.01 | 63.64 | 2.84 |
| Huihui UD-IQ3_XXS | 53/53 | 12,370 | 10.99 | 26.04 | 10.52 |
| Qwen4 35B A3B IQ2_M | 42/42 | 12,916 | 8.17 | 5.47 | 36.20 |

**Qwen4 used system RAM.** The backend reported 42/42 layers on GPU alongside 12,364 MiB of CUDA model buffers, two CPU-mapped model buffers of 515 and 10,987 MiB, and a CPU attention operation. Mapped size describes an address range. The container peak only counts memory charged to that container. Neither figure determines how many CPU weight pages were resident. The CUDA layer count alone cannot establish full GPU residency.

| Completed read and correct badge repair | Run 1 | Run 2 | Run 3 | Mean |
| --- | ---: | ---: | ---: | ---: |
| GSQ-RCO IQ3_XXS | 47.83 s | 47.55 s | 43.43 s | 46.27 s |
| AtomicChat IQ3_XXS | 50.37 s | 50.42 s | 51.46 s | 50.75 s |

Qwen4 completed its only passing badge repair in 6.53 s, including the read. Comparing that single time with a three-case mean would favor the model that missed two cases.

The limited run used a fit target of 10,400 MiB free on the 16,276 MiB P100. This placed 16 layers on CPU. This is a capacity experiment only. An RTX 2070, desktop CPU and Windows backend could produce different timings.

## Reproduce

Use the revisions and SHA-256 hashes in the [record](large-worker-screen.json). Run the [badge and dialogue probe](worker_screen.py) and then the [van probe](worker_followup.py) on one warmed server per row. Use the [4B launch settings](worker-screen.md#reproduction) with **production stopped**, no swap, a 16 GiB host limit for Glimmer and 23 GiB for Qwen4. Allow 120 seconds per request and 350 per script. A correct tool call receives a synthetic file. No generated code is executed. Inspect the returned formulas against the examples and arbitrary-precision requirement.

All runs used stock llama.cpp b13449 with CUDA fusion disabled, 4,096 context, five CPU threads, a 256-token reasoning budget and the same request for thinking off. Templates can interpret that request differently. The Huihui launcher exited during the follow-up. Its running probe finished all six calls and the operator restored the service manually. The 384-token output limit includes tokens spent before the final answer. The GSQ-RCO control uses the deployed file with the same short test settings as the other files. Neither the optional Strata runner nor the deployment's 65,536-token context was used. Downloads and ordinary server load may affect timings.
