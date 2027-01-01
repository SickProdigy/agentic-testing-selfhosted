# Glimmer and Qwen4 follow-up trials

[Glimmer and Qwen4 comparison](large-worker-screen.md) · Local compatibility and response quality

[Small Qwen GGUF compatibility results](worker-screen.md) · Direct P100 calls with simulated tools

The primary comparison is still [Milestone 1](milestone-1.md). The [January run](milestone-1-january.md) covers GSQ-RCO Glimmer, AtomicChat Glimmer and OpenUncensored Qwen4 via focused Hermes. The optional publisher runtime and managed-worker comparisons remain separate. A model file, an inference runtime and a routing change can each affect the outcome. Change one at a time.

## Model identity check

On December 30, 2026 the active P100 llama.cpp server reported a 65,536-token slot. We hashed its configured Muse Glimmer 1.5 30B GSQ-RCO IQ3_XXS GGUF. The 12,627,774,976-byte file matched the [publisher's file at revision c70ce50](https://huggingface.co/alesha-pro/Muse-Glimmer-1.5-30B-Uncensored-Strata/blob/c70ce50d73aa807db7d6bc582dacc2116dfd23db/gsq-rco-gguf/Muse-Glimmer-1.5-30B-GSQ-RCO-IQ3_XXS.gguf) exactly.

```
SHA-256  744d7b43e7b256047920671588dc3e6ad6fb23b99f5cc68e512cfc856c620762
```

The [model card](https://huggingface.co/alesha-pro/Muse-Glimmer-1.5-30B-Uncensored-Strata) describes unchanged upstream weights and an optional runtime control vector. Its documented Glimmer steering mode needs the Linux SM 8.6 runner. The standard Windows package lacks that mode. Neither the Tesla P100 nor the Windows RTX 2070 matches this recipe. The existing file is useful as a standard inference control. The original seven-task Glimmer result used **UD-IQ3_XXS**, a different quantization.

## Test queue

| Candidate | First check | Status |
| --- | --- | --- |
| Glimmer GSQ-RCO IQ3_XXS | Use the verified GGUF on stock llama.cpp with the focused Hermes profile | File verified. Passed 7/7 on the P100 |
| Glimmer publisher runtime | Compare identical weights and prompts with the optional mode off and on, on compatible hardware | Hardware pending |
| [Qwen4-35B-A3B GSQ-RCO](https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF) | Check total memory including auxiliary tables, engine support and tool calls | Pending compatibility check |
| [Qwen4-35B-A3B alternative quants](https://huggingface.co/alesha-pro/Qwen4-35B-A3B-Uncensored-GGUF) | Compare against the historical UD-IQ2_XXS control and deduplicate by digest | Pending compatibility check |

## Matched trial

1. Start with the same incident-report CLI seed and exact prompt. Pin the Hermes image, focused tools, model revision, template, context, sampler and timeout. Keep private hosts and credentials outside the fixture.
2. Run the direct and managed paths on the same physical worker and model where available. Compare the P100 separately when changing hardware. Record queue, startup, generation and total time including repeated model loads.
3. Grade the upstream issue, linked fork PR, unchanged main, published tests, independent checks, documentation and final review link. Classify failures before inference separately.
4. Repeat promising candidates on a fresh project, then run the same-PR review sequence and billing cases. Keep long-context experiments for candidates that pass the original tasks.

The [runner](https://github.com/SickProdigy/llm-harness-testing/tree/main/fixtures/milestone) uses the original disposable Gitea fixture. The managed transport rehearsal reached the incident-report prompt with 11 tools and a simulated reply. It establishes setup only.
