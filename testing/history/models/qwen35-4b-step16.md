# Qwen3.5-4B fixed-step 16 adapter

The local training pilot used a different checkpoint from the [two-update adapter](qwen35-4b-adapter.md). The echo-command comparison paired the fixed-step 16 adapter against the original-source Q6. Both used 98,304 context, Q4_0 K/V, 33 GPU layers, 39 native tools and temperature zero.

**Decision.** Retain this as training evidence. The original-source Q6 and fixed-step 16 adapter each passed 1/15 native behavior checks on the held-out echo task. Both left the source unchanged and added no tests. The adapter SHA-256 was `840c5a513c570d19a09c610f5dc2aae833694631a7b3d0a9d63041dd860539dd`.

[All models and comparison criteria](README.md)
