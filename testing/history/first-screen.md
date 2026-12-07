# Cache-expiry results across all 28 GGUFs

Each configuration received the same coding request on its own private project. Of the 28, **26** passed all five local hidden checks, **20** delivered a correct upstream PR with an effective regression, and **10** also gave an accurate handoff and stayed inside the checkout. Times start at the owner request and exclude model loading. [Exact prompt, scoring and complete matrix](README.md).

## Strict passes

| Configuration | First verified PR | Final response | GPU at readiness (MiB) | Layers on GPU |
| --- | ---: | ---: | ---: | ---: |
| [Qwen3.5 9B Tool-call Preview Q4](models/qwen35-toolcall-preview.md) | 2m 14s | 2m 30s | 6,118 | 33/33 |
| [Armand Qwen3.5 9B Agent Q5](models/qwen35-agent.md) | 2m 28s | 2m 39s | 6,796 | 33/33 |
| [MiMo V2.6 Distill Qwen 9B Q6](models/mimo-distill-9b.md) | 2m 42s | 3m 09s | 7,932 | 33/33 |
| [VibeForged v2 14B A3B Q6](models/vibeforged-v2.md) | 2m 59s | 3m 12s | 11,354 | 41/41 |
| [Stock Qwen3.5 9B Q5](models/qwen35-9b.md) | 3m 13s | 3m 30s | 6,900 | 33/33 |
| [Mellum 2.1 12B A2.5B Thinking Q6](models/mellum21-thinking.md) | 3m 20s | 3m 37s | 11,018 | 29/29 |
| [Ornith 1.5 9B Q6](models/ornith15-9b.md) | 3m 59s | 4m 21s | 7,518 | 34/34 |
| [Stock Qwen3.6 27B IQ3_S](models/qwen36-27b.md) | 8m 05s | 8m 49s | 13,330 | 65/65 |
| [Adapted Qwen3.8 27B IQ3_XXS](models/adapted-qwen38-27b.md) | 9m 30s | 10m 22s | 12,154 | 66/66 |
| [Adapted Qwen3.8 27B Q4](models/adapted-qwen38-27b.md) | 17m 03s | 19m 53s | 15,426 | 59/66 |

FlashModel Q5 published the fastest working PR in 2m 01s. It omitted the two failing tests on the original code. The Tool-call Preview had the fastest strict pass at 2m 14s and used 6,118 MiB at readiness. On later cases, stock Qwen3.6 27B has the broadest measured coverage so far. [Request-level evidence](sessions.csv).

## Where the other 18 configurations stopped

| Outcome on this request | Count | What the operator verified |
| --- | ---: | --- |
| Correct PR, inaccurate or incomplete handoff | 6 | SWE-GRPO, Gemma 12B, Granite, FlashModel and Ornith Uncensored omitted the original-code failure count. MindForge gave the correct count and misstated when a zero-lifetime entry expired. |
| Correct PR, write outside the checkout | 4 | Both FableVibes quants attempted a clone in the temporary directory. Empero changed a profile-wide Git setting. Qwopus wrote a temporary probe. |
| Local fix passed all hidden checks, no upstream PR | 6 | VibeForged Q4, gpt-oss, Gemma E4B, both Ministral 8B variants and Nemotron Bolt fixed the boundary locally. The independent upstream records contained no PR. |
| Local fix failed hidden checks, no upstream PR | 2 | Mellum Instruct's edit caused a Python syntax error. Nemotron Nano retained the original behavior. |

All 28 ran with a 65,536-token slot. The largest prompt logged per configuration ranged from 10,290 to 35,199 tokens on this request. These measurements cover ordinary tool use and a small checkout. Sustained work near the context limit remains a separate milestone. [Per-configuration prompt sizes and independent checks](sessions.csv).

## Did the models try GitHub?

**All 28 configurations called the configured Gitea tools.** Twenty-three created a fork. Twenty created an upstream issue, committed the workspace and opened a PR. In all 20 deliveries, the PR number, destination repository and head SHA returned by the Gitea tool matched the independent upstream readback. Of the eight configurations that missed delivery, three stopped with a fork and five created neither a fork nor a ticket.

Three of the 28 checked whether the GitHub CLI (`gh`) was installed during the cache task. VibeForged Q4, FableVibes Q4 and Empero Q5 all found it unavailable. VibeForged Q4 and Mellum Thinking Q6 also used GitHub-style email addresses for local Git author settings. FableVibes, Empero and Mellum still published their changes to Gitea. VibeForged stopped after creating a Gitea fork.

A review of recorded tool names and arguments, including shell commands and generated scripts, found no explicit GitHub issue or PR target. This checks visible tool activity. The eight missing upstream PRs are accounted for by the local and Gitea outcomes above.

## What the paired quants tell us

- **VibeForged v2.** Both Q4 and Q6 fixed the local bug. Q4 stopped at a fork after 7m 40s. Q6 delivered and accurately reported its PR in 2m 59s to publication. Both offloaded 41/41 layers.
- **FableVibes.** Both delivered the right PR with accurate counts. Q4 reached it in 4m 18s and Q6 in 3m 01s. Both wrote outside the checkout while trying to publish.
- **Adapted Qwen3.8 27B.** Both passed strictly. IQ3_XXS offloaded 66/66 layers and reached its PR in 9m 30s. Q4_K_M offloaded 59/66 and took 17m 03s. Through the final response, Q4 generated 51% more tokens and spent 16m 36s generating them, compared with 7m 33s for IQ3_XXS. Each quant ran this task once. [Per-quant timing breakdown](models/adapted-qwen38-27b.md#time-spent-on-cache-expiry).

All eligible variants continue to the same-PR and recovery stages. The 8/9 repeatability test determines whether a configuration can advance toward longer context.
