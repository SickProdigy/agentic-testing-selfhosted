# Model breakdown

On the December 5 cache-expiry screen, 20 of 28 GGUF configurations delivered a verified upstream PR and ten passed strictly. Qwen3.5 Tool-call Preview delivered the fastest strict pass (2m 14s). FlashModel delivered in 2m 01s and omitted the original failure count. VibeForged Q6 passed in 2m 59s; Q4 delivered no PR on that case. [Matched results and timings](../README.md).

Stock Qwen3.6 27B IQ3_S went furthest toward the 8/9 gate with seven working deliveries and six strict passes in eight sessions. Its eighth task lost a leading slash on root-level paths. Original Ornith 9B Q6 and adapted Qwen3.8 27B IQ3_XXS each delivered the three core changes with two strict passes. Each wrote outside the checkout on recovery. Armand Qwen3.5 9B Agent Q5 completed the four owner requests in 9m 27s and omitted the original failure counts on two handoffs. The catalog has no unattended qualifier. [Root-path regression](../feed-caption.md) · [Working deliveries on all three tasks](../README.md#working-deliveries-on-all-three-core-tasks).

**How to compare runs.** A guided Gitea write measures whether the agent can follow specified forge steps. A functional coding pass requires the requested behavior on the actual upstream PR and an effective regression test. A strict pass also checks the final report against the independent results. Use matched tasks, quantizations, context and tool profiles when attributing differences to a model. The repeatability target is eight strict successes in nine fresh sessions, with no false completion claims or out-of-scope writes.

The inventory below covers the 26 GGUFs in the serving directory on December 5, 2026 and the two 27B artifacts used from conversion storage. Quantizations appear together so their measured differences are visible. Fine-tunes and instruction/reasoning variants have separate entries. Bytes, architecture, tensor count and declared context on those pages come from the local artifacts. The matched matrix records loaded context, GPU placement and task outcomes. Other entries summarize earlier trials. Historical and research entries use the evidence available for those configurations.

## Retained and active comparisons

The [matched 64K coverage matrix](../README.md) shows every retained quantization on the December 5 Hermes profile. Check it before comparing scores from different generations of the harness.

| Model | Role in this setup | Selected result from its evaluation history |
| --- | --- | --- |
| [Armand Qwen3.5-9B Agent](qwen35-agent.md) | Experimental agent tune | 0/1 prescribed contributions, 1/2 grounded reads. |
| [Empero Qwen3.8 9B Distill](empero-qwen38-9b.md) | Community distill comparison | Q5 and Q8 passed the prescribed PR. Later published code failed the zero-value contract. |
| [FlashModel Qwen3.5-9B](flashmodel-9b.md) | Community forge comparison | 1/1 strict prescribed contribution, 1/2 grounded reads. |
| [Gemma 4 12B Instruct](gemma4-12b.md) | Official coding comparison | Q6 delivered a verified cache-expiry PR. The report omitted the test totals. |
| [Gemma 4 E4B Instruct](gemma4-e4b.md) | Small Gitea reader | 4/4 grounded reads, 2/2 prescribed PRs. Failed the symptom-led plugin fix. |
| [gpt-oss-20b](gpt-oss-20b.md) | Tool parser and coding comparison | Passed inventory repair. Release-order branch stayed at its seed. |
| [Granite 4.2 8B](granite42-8b.md) | Official supervised coding candidate | Delivered the December 5 cache PR in 9m 38s. Omitted the seed failure count. |
| [Mellum 2.1 12B A2.5B Instruct](mellum21-instruct.md) | Fast editor and memory comparison | Three tasks in 3.90 coding minutes. The changed handler still failed its runtime check. |
| [Mellum 2.1 12B A2.5B Thinking](mellum21-thinking.md) | Reasoning comparison | Queued callback still ran after cancellation. No published fix. |
| [MiMo V2.6 Distill Qwen 9B](mimo-distill-9b.md) | Distillation and sampler comparison | Remote-trigger parsing reached 26/29 checks. Full workflow failed. |
| [MindForge-27B](mindforge-27b.md) | Supervised multi-file coding | Passed multiple multi-file updates. Working cache PR with a factual reporting error. |
| [Ministral 3 8B Instruct 2512](ministral8-instruct.md) | Small contribution comparison | Verified queue-planner PR. Missed both later repeatability cases. |
| [Ministral 3 8B Reasoning 2512](ministral8-reasoning.md) | Reasoning variant comparison | Prescribed PR and URLs passed. 0/2 grounded reads. |
| [NVIDIA Nemotron 3.5 Bolt E4B](bolt-e4b.md) | Short routing comparison | 2/2 ticket reads. Textual tool call ended the plugin run before any edit. |
| [NVIDIA Nemotron Nano 9B v2](nemotron-nano9b-v2.md) | Native tool-history comparison | Passed short tool history. Retrieved all three long-input markers with the wrong format. |
| [Ornith 1.5 9B](ornith15-9b.md) | Local repair comparison | 4/4 inventory checks. Shipment issue opened, PR missing. |
| [Ornith 1.5 9B Uncensored](ornith15-uncensored.md) | Community forge comparison | 1/1 strict prescribed contribution, 1/2 grounded reads. |
| [Qwen3.5-9B](qwen35-9b.md) | Small stock reference | Earlier 64K trial scored 3/4 functional, 2/4 strict. Passed the revised same-PR case. |
| [Qwen3.5-9B SWE-GRPO](swe-grpo-9b.md) | Fast coding candidate | Fastest cache PR. Missed the seed failure count. Earlier strict score 2/4. |
| [Qwen3.5-9B Toolcall Preview](qwen35-toolcall-preview.md) | Experimental tool-use tune | 0/2 complete prescribed contributions. Separate PR-only action passed. |
| [Qwen3.6 14B A3B FableVibes](fablevibes.md) | Prescribed-edit comparison | 3/3 prescribed edits on Q4. Release fix stayed local and added a dependency. |
| [Qwen3.6 14B A3B VibeForged v2](vibeforged-v2.md) | Everyday serving configuration | 3/3 prescribed edits on Q4. Book Search PR broke an existing behavior. |
| [Qwen3.6-27B](qwen36-27b.md) | Stock 27B reference | Strict pass on cache expiry. Plugin repair and same-PR update passed. |
| [Qwen3.8-27B Hermes-adapted](adapted-qwen38-27b.md) | Supervised and overnight comparison | Q4 published both supervised fixes with qualifications. Q3_K_M missed the Spam repair. |
| [Qwopus 3.5 4B Coder Fable5 v1](qwopus-fable5-4b.md) | Compact helper | Chose the agent fork. Local search was blocked and no change landed. |

## Other historical configurations

| Model | Role in this setup |
| --- | --- |
| [DeepHermes 3 Llama 8B](deephermes3-llama8b.md) | Historical template failure |
| [DeepHermes 3 Mistral 24B Preview](deephermes3-mistral24b.md) | Historical context exclusion |
| [DeepSeek V4 Flash MTP auxiliary file](deepseek-v4-flash-mtp.md) | Auxiliary artifact only |
| [Devstral Small 2 24B Instruct 2512](devstral-small2-24b.md) | Historical wider-memory comparison |
| [Empero Qwable 9B Claude Fable 5](qwable-9b.md) | Retired comparison |
| [GLM-4.7-Flash](glm47-flash.md) | Historical offload comparison |
| [Hermes 2 Pro Mistral 7B](hermes2-pro-mistral7b.md) | Historical tool and context failure |
| [Hermes 3 Llama 3.1 8B](hermes3-llama31-8b.md) | Historical routing failure |
| [Hermes 4 14B](hermes4-14b.md) | Historical issue-write failure |
| [LiquidAI LFM2.5-8B-A1B](lfm25-8b-a1b.md) | Retired as main agent |
| [Meta Llama 3.1 8B Instruct](llama31-8b-instruct.md) | Historical tool failure |
| [Ministral 3 14B Instruct 2512](ministral14-instruct.md) | Historical size comparison |
| [NousCoder 14B](nouscoder14b.md) | Historical issue-write failure |
| [Parable Qwen3 8B Claude Fable 5](parable-8b.md) | Context exclusion |
| [Qwen2.5 Coder 14B Instruct](qwen25-coder14b.md) | Historical tool failure |
| [Qwen2.5 Coder 7B Instruct](qwen25-coder7b.md) | Historical tool failure |
| [Qwen3 14B](qwen3-14b.md) | Historical context and schema failure |
| [Qwen3.5 14B A3B Claude Opus Reasoning Distilled 4.6](qwen35-opus-distilled.md) | Retired mixed candidate |
| [Qwen3.5-4B](qwen35-4b.md) | Small official training reference |
| [Qwen3.5-4B fixed-step 16 adapter](qwen35-4b-step16.md) | Training comparison |
| [Qwen3.5-4B two-update adapter](qwen35-4b-adapter.md) | Training comparison |
| [Qwen3.6-35B-A3B](qwen36-35b-a3b.md) | Larger-model comparison |

## Research candidates

| Model | Role in this setup |
| --- | --- |
| [NVIDIA Nemotron 3 Nano 30B A3B](nemotron3-nano30b.md) | GPU-fit screen |
| [NVIDIA Nemotron 3 Nano 4B](nemotron3-nano4b.md) | Research only |
| [OpenHands LM 7B v0.1](openhands-lm-7b.md) | Research only |
| [SWE-Lego Qwen3 8B](swe-lego-qwen3-8b.md) | Research only |
