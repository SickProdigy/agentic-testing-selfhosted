# Qwen3.6-35B-A3B

**Configuration.** Q4_K_XL and IQ3_S.

**Decision.** At 98,304 context IQ3_S fit all 41 layers on the P100 and passed the short tool-history check. On a fresh coding task it mishandled a running callback, added four tests of which one failed, and published nothing. The Q4 CPU-expert run passed an earlier prescribed contribution in 154.3s. These are different quants and task demands.

[All models and comparison criteria](README.md)
