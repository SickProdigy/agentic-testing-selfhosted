# Worker limit repair and follow-up

Both models started from seed `259030438d5fed5e460466068107a92adca23108` in separate disposable Gitea instances. Hermes used the focused Gitea and workspace tools, llama.cpp b13449, a 65,536-token slot and one P100.

## Requests

> Our jobs CLI reads a JSON config, but the worker ignores its limit. Make a configured positive integer limit control how many jobs are printed, preserving order and duplicates. Keep the default of three when the key is absent and keep existing Python callers working. Invalid configured limits (including booleans) should exit the CLI with status 2 and no job output. Add regression tests and send the tested fix upstream for review.

> On that same PR, add a per-invocation --limit N option. A valid override takes precedence even if the configured limit is invalid. An invalid override must exit 2 without printing jobs. The setting must never persist to the config. Keep the existing programmatic caller and config-only behavior working, and add tests.

## Independent review

The operator fetched each published head, checked the upstream issue link and fork branch, ran the submitted unittest suite, and exercised the CLI from another directory. The initial grader checked the original Python caller and eight CLI cases. The follow-up repeated those and added five cases for override precedence, validation and config preservation. The seed failed the repair check and a reference implementation passed both phases. Each model returned the correct PR link twice, advanced its original PR, and left upstream main at the seed.

| Model | Initial head | Project tests | Follow-up head | Project tests |
| --- | --- | ---: | --- | ---: |
| Qwen4 | `86f3bf2f` | 13/13 | `821b08ec` | 19/19 |
| Glimmer | `24a97917` | 9/9 | `7550c9fb` | 14/14 |

Startup through grading used a 16 GiB Docker reservation, a 24 GiB host limit and disabled container swap. The resource logger read the cgroup memory peak (including file cache) and sampled anonymous memory and GPU memory about every ten seconds. Sampled container swap stayed at zero. Earlier batching-trial RAM values cover the graded requests only. One fresh attempt per model on each project measures observed delivery and timing; no hosted Codex control was run.

[Model comparison and memory measurements](../README.md#multi-file-cli-repair)

## Same model across harnesses

On this seed and Qwen4 checkpoint, focused Hermes delivered both passing revisions in **10m 39s**, and OpenCode 2.5.0 delivered both in **14m 22s**. Both linked the upstream issue and returned the correct PR link twice. OpenHands agent-server 1.19.1-python passed the independent initial checks locally and opened the issue, but its replacement repository lacked a fork relationship. It finished in **15m 58s** with zero upstream PRs. This compares the configured harnesses, one attempt each. The repeatable runner and cross-harness results live in the companion repository named `llm-harness-testing`.
