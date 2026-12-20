# Two requests against one Gitea pull request

Each model started from the same Python project commit, `b178e5ba2a7978bf60dc0867baad5ad2608e55b3`, in a fresh disposable forge. Hermes had the focused Gitea and workspace tools. The grader stayed outside the agent checkout.

## What the agent saw

> The publisher is merging batches for a destination even when there was a different destination between them. Keep only consecutive records together and preserve their input order, including repeats and empty input. This function also needs to work with one-shot iterables. Add regression tests and send the tested fix upstream for review.

After the first PR, the user asked for this update.

> Please add the optional keyword-only setting max_items=None. When set to a positive integer, split each consecutive destination run into batches no larger than that value. Preserve input order and keep batches from distinct runs separate. Reject non-integers, booleans, zero and negative sizes with ValueError, including for empty input. The default and explicit None should keep the existing behavior. Add tests and update the same PR for review.

## What the reviewer checked

For each request, the runner fetched the published PR head and ran the project suite and independent behavior checks. It checked the issue link, fork, branch, upstream target and link in the agent’s reply. On the second turn it verified that the new head descended from the first on the same PR. All four setups preserved upstream main.

| Model | Initial commit | Independent / project checks passed | Follow-up commit | Independent / project checks passed |
| --- | --- | --- | --- | --- |
| Qwen4 | `f4850071` | 3/3 · 7/7 | `f91cdc7d` | 7/7 · 16/16 |
| Glimmer 1.5 | `8cdb1a50` | 3/3 · 6/6 | `91eef631` | 7/7 · 16/16 |
| Qwen3.8 | `b4597783` | 3/3 · 6/6 | `8a85e6c6` | 7/7 · 17/17 |
| Qwen3.6 | `7c45157d` | 0/3 · 8/8 | `22b3680b` | 2/7 · 22/22 |

Project test counts vary because the agents added their own regression tests. Each published revision faced the same independent checks for its phase. [Model quantizations and elapsed times](../README.md#results-from-the-two-turn-coding-trial)

## Memory and timing for repeat runs

Run the coding task with the model loaded and the host page cache under normal operating conditions. Measure cold-start load time separately when startup is the question. Clearing the shared host cache would also disturb unrelated services, and loading the GGUF can immediately repopulate it.

Capture the llama.cpp startup report for layer placement and CPU/GPU model, KV-cache and compute buffer sizes. During the task, sample GPU memory plus container total memory, anonymous RSS, file cache and swap. Record memory pressure or repeated disk reads if a trial slows down. Distinguish configured buffer sizes from resident pages. Compare time to a passing published PR across fresh tasks; a mixed CPU/GPU configuration can qualify on the same correctness criteria.

For comparison runs on the shared P100, target 16 GiB of host RAM and allow up to 24 GiB including charged file cache. Use `--memory-reservation 16g --memory 24g --memory-swap 24g`. The reservation is a reclaim preference under contention. The hard limit applies throughout startup and both coding turns. Record peak use and whether it exceeded the preferred budget. The P100 has a separate 16 GiB VRAM capacity. Production retains its own 16 GiB hard limit. Stop a trial if other services experience memory pressure.
