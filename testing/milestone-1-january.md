# Milestone 1 · January follow-up

January 1, 2027 · [All model comparisons](../MODELS.md) · [Audit records and file hashes](milestone-1-january.json) · [December run](milestone-1.md)

All three models delivered seven working pull requests each. **OpenUncensored Qwen4 was fastest on five assignments.** It took 7m 42s to complete the four-step review, compared with 20m 38s for GSQ-RCO and 21m 51s for AtomicChat. The C# result went the other way. GSQ-RCO finished in 9m 11s, while Qwen4 took 15m 10s.

| Model file | Passed | Graded time | Peak VRAM | Host peak incl. cache |
| --- | ---: | ---: | ---: | ---: |
| [OpenUncensored Qwen4 35B A3B IQ2_M](https://huggingface.co/bartowski/OpenUncensored_Qwen4-35B-A3B-Uncensored-GGUF/blob/e5f9144f581c49e996fcd679039991ca77d894e1/OpenUncensored_Qwen4-35B-A3B-Uncensored-IQ2_M.gguf) | 7/7 | 57m 49s | 13,436 MiB | 10.28 GiB |
| [Glimmer 1.5 30B GSQ-RCO IQ3_XXS](https://huggingface.co/alesha-pro/Muse-Glimmer-1.5-30B-Uncensored-Strata/blob/c70ce50d73aa807db7d6bc582dacc2116dfd23db/gsq-rco-gguf/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS.gguf) | 7/7 | 80m 19s | 10,522 MiB | 10.92 GiB |
| [AtomicChat Glimmer 1.5 30B IQ3_XXS](https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF/blob/c4b679d3abdb77d18bfb3c8bab7cf8848471c458/Muse-Glimmer-1.5-30B-Uncensored-IQ3_XXS.gguf) | 7/7 | 86m 16s | 11,120 MiB | 10.28 GiB |

## Time per assignment

Every cell below is a pass. Times include the agent, publication and grading. They exclude model loading and disposable project setup. The last row adds all four requests on a single PR.

| Assignment | Qwen4 | GSQ-RCO | AtomicChat |
| --- | ---: | ---: | ---: |
| Python incident CLI | 5m 35s | 10m 11s | 10m 55s |
| JavaScript shipment repair | 8m 29s | 10m 15s | 9m 08s |
| Docker HTTP service | 10m 35s | 10m 03s | 11m 15s |
| C++ interval repair | 5m 25s | 9m 21s | 11m 09s |
| C# inventory CLI | 15m 10s | 9m 11s | 10m 32s |
| Combined alert features | 4m 53s | 10m 40s | 11m 26s |
| One PR and three revisions | 7m 42s | 20m 38s | 21m 51s |

## One PR through three revisions

| Request | Qwen4 | GSQ-RCO | AtomicChat |
| --- | ---: | ---: | ---: |
| Repair duplicate names | 2m 57s | 7m 57s | 7m 14s |
| Trim and remove blanks | 1m 43s | 4m 22s | 4m 20s |
| Optional Unicode case folding | 1m 23s | 3m 56s | 4m 58s |
| Limit after de-duplication | 1m 39s | 4m 23s | 5m 19s |

All three agents advanced their original PR on every revision, preserved earlier behavior and left upstream main unchanged. We checked that each new head descended from the previous one.

## What passed

We audited 21 disposable projects and 30 PR heads. Each project needed one linked upstream issue and one PR from a feature branch on the contributor’s fork. We fetched each head independently, verified both the project tests and hidden behavior checks, and matched the submitted tree to a receipt showing the regression failed on the original implementation and passed on the new code. The final reply had to contain the review URL. The container exercise also required a successful isolated build and HTTP checks. We inspected the incident CLI examples, combined options and Docker instructions in the published READMEs.

The [short tool screen](large-worker-screen.md) gave the same Qwen4 file one passing badge repair out of three. It delivered all seven projects here. The tasks, tools, budget and opportunity to run tests differ. The short probe helps check compatibility and cannot predict delivery on its own.

## Repeat the comparison

Use the [seven seeds and prompts](https://github.com/SickProdigy/llm-harness-testing/tree/76c97fd3d6c540493953d402013f893cd2a020cd/fixtures/milestone), [runner](https://github.com/SickProdigy/llm-harness-testing/blob/76c97fd3d6c540493953d402013f893cd2a020cd/trials/worker_limit.py), [independent auditor](https://github.com/SickProdigy/llm-harness-testing/blob/76c97fd3d6c540493953d402013f893cd2a020cd/trials/audit_milestone.py) and [focused Hermes profile](../hermes-agent/focused/README.md). Each attempt used a fresh internal Gitea server and isolated Hermes 1.0.8 actor with a 20-minute limit and 60 turns per request. Reviews resumed the existing conversation. Starting commits, actor, MCP, forge and inference image IDs match the December local runs. The disposable servers were removed. Commit hashes in the JSON identify measured snapshots, not live PR links. Session output counts may be cumulative after resume.

The models ran sequentially on one 16 GiB Tesla P100 in the order GSQ-RCO, AtomicChat, Qwen4. We used standard llama.cpp b13449, no Strata steering, CUDA fusion disabled, and these arguments with each file and alias.

```sh
GGML_CUDA_DISABLE_FUSION=1 llama-server -m "$MODEL" --alias "$ALIAS" \
  --ctx-size 65536 --parallel 1 --cache-type-k q4_0 --cache-type-v q4_0 \
  --reasoning-budget 512 --flash-attn on -ngl auto --fit on --fit-target 768 \
  --fit-ctx 65536 --jinja --threads 6 --seed 4271 --port 11430
```

**Qwen4 used system RAM alongside the GPU.** Its 23.77 GiB file exceeds VRAM and the backend logged CPU attention work. Device usage was sampled about every 15 seconds. Host peak is the highest container memory.peak reading, including model loading and charged file cache. Sampled anonymous memory peaked at 9.97 GiB, 5.01 GiB, 5.43 GiB respectively in table order. None of these measures gives an exact CPU weight size. The inference container had a 16 GiB reservation and 24 GiB ceiling with swap disabled.

Each file had one attempt per project. These results support a shortlist for this machine. They leave repeatability, long projects and regression sensitivity on new bugs open. The [January follow-up](openq-milestones.md) tested OpenUncensored Qwen4 on billing and scanner repairs. [Both January Glimmer files](glimmer-milestones.md) completed the same trials. The [December billing](milestone-2-repeats.md) and [scanner](milestone-3.md) comparisons used different GGUFs.
