# Serve Qwen on the P100

Run these commands in the `llama.cpp/` directory on a Linux Docker host with Docker Compose v2.30+ and NVIDIA Container Toolkit. The tested card was a 16 GiB Tesla P100. The pinned CUDA image was built from llama.cpp commit `2ed8d0971`. Allow about 12 GiB of disk space for the GGUF in addition to the container image.

## Download the tested conversion

```sh
mkdir -p models
file=Qwen3.6-27B.i1-IQ3_S.gguf
revision=8fa7ccfad38a7cef35b15bbbfd877129e9f56a39
curl --fail --location --retry 3 --continue-at - \
  --output "models/$file" \
  "https://huggingface.co/mradermacher/Qwen3.6-27B-i1-GGUF/resolve/$revision/$file"
printf '%s  %s\n' a2946ad52ddd431ae4897ed9a32c95358227d6b0fe1404a65ca7cad33604818c "models/$file" | sha256sum --check
```

If the verified file already exists on this Docker host, export `LLAMA_MODEL_DIR` as the absolute path to its directory. Compose mounts it read-only. [Official Qwen weights](https://huggingface.co/Qwen/Qwen3.6-27B) · [Pinned IQ3_S conversion](https://huggingface.co/mradermacher/Qwen3.6-27B-i1-GGUF/blob/8fa7ccfad38a7cef35b15bbbfd877129e9f56a39/Qwen3.6-27B.i1-IQ3_S.gguf).

## Start and verify

```sh
docker network inspect agentic-testing-inference >/dev/null 2>&1 || docker network create agentic-testing-inference
docker compose up -d --wait --wait-timeout 420
curl -fsS http://127.0.0.1:8080/health
curl -fsS http://127.0.0.1:8080/v1/models
docker compose logs llama-cpp | grep 'offloaded.*layers'
```

Expect the API to advertise `Qwen3.6-27B.i1-IQ3_S.gguf`. On the tested P100, llama.cpp offloaded 65/65 layers and used 13,330 MiB at readiness. The Compose command uses one 65,536-token slot, Q4_0 K/V caches, flash attention, six CPU threads, seed 4271 and a 512-token reasoning budget. The server's automatic fit can choose a different placement if other processes occupy VRAM.

Only the host loopback interface publishes port 8080. If it is occupied, set `LLAMA_PORT` before starting and use that port in the two curl commands. Hermes always uses `http://llama-cpp:8080/v1` inside Docker. To shut down this example, run `docker compose down` in this directory. Continue with the [Hermes setup](../hermes-agent/README.md).
