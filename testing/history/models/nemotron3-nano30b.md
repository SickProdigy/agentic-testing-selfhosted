# NVIDIA Nemotron 3 Nano 30B A3B

**Configuration.** Q3_K_M and IQ2_XXS size screen.

**Decision.** The examined files exceed 18 GB before allocating context and working buffers on the 16 GiB P100. This is a size-based deferral. No model-quality grade follows from it.

## Source and configuration

The pinned Q3_K_M file is 18,987,122,912 bytes and IQ2_XXS is 18,010,755,296 bytes. [Quantization inventory](https://huggingface.co/bartowski/nvidia_Nemotron-3-Nano-30B-A3B-GGUF/tree/1fc64d5b160654ec892df2708aa893b0e96e6491).

[All models and comparison criteria](README.md)
