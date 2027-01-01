# A working Hermes and llama.cpp setup for Gitea on one Tesla P100

Stock Qwen3.6-27B IQ3_S handled three fresh Python repairs and both requested follow-ups through Hermes. Each repair had to reach an upstream Gitea pull request from the agent’s fork. For each follow-up, the agent had to update the existing PR. We recommend this setup for coding with human review.

This page covers the original Qwen3.6 Compose baseline and its adapter comparisons. For the later Qwen4 and Glimmer trials, see the [current model comparison](../MODELS.md#seven-project-comparison). The [training project](/SickProdigy/llm-training-testing) contains the public recipes and P100 measurements.

## Tested configuration

| Component | Setting |
| --- | --- |
| Hardware | One Tesla P100 PCIe with 16 GiB VRAM |
| Model | Official Qwen3.6-27B weights in the public `Qwen3.6-27B.i1-IQ3_S.gguf` conversion, 11.57 GiB on disk |
| llama.cpp | 65/65 layers on the GPU, one 65,536-token slot, Q4_0 K and V caches, flash attention enabled |
| Generation | 512-token reasoning budget, seed 4271 |
| GPU memory at readiness | 13,330 MiB with stock Qwen |
| Hermes | A selected project checkout, focused Gitea tools v0.1.11 and a workspace publisher v0.1.6 |
| Forge permissions | The agent could open upstream issues and PRs and write branches on its own fork. A human retained merge control. |

The model file has SHA-256 `a2946ad52ddd431ae4897ed9a32c95358227d6b0fe1404a65ca7cad33604818c`. [Official model](https://huggingface.co/Qwen/Qwen3.6-27B) · [Exact GGUF revision](https://huggingface.co/mradermacher/Qwen3.6-27B-i1-GGUF/blob/8fa7ccfad38a7cef35b15bbbfd877129e9f56a39/Qwen3.6-27B.i1-IQ3_S.gguf).

The focused tools and publisher were custom Hermes integrations. They exposed issue, fork, feature-branch and PR operations. The publisher checked that the commit sent for review matched the tested checkout. The verified handoff gave the owner the PR link, tested commit, test total and outcome of running the submitted tests against the original code. These components matter when comparing this result with a default Hermes installation.

## What passed

| Stock Qwen task | Checks on the published commit | Time to final reply |
| --- | --- | --- |
| Chapter lookup repair | 8/8 | 8m 07s |
| Snapshot retention repair | 9/9 | 14m 13s |
| Add service filtering on that snapshot PR | 14/14 | 5m 21s |
| Library ISBN validator repair | 8/8 | 22m 14s |
| Add canonical ISBN formatting on that library PR | 15/15 | 5m 15s |

Each row used an independently cloned PR head and checks kept outside the agent’s workspace. The library request ended with “Cover the regression and send the tested fix upstream for review.” It gave no tool name. Stock chose Gitea, opened the issue and PR, then advanced the same PR after the second request. The published project suite passed 13 tests on the first commit and 22 on the second.

## Where the recommendation ends

On a separate JavaScript build from an empty directory, stock produced a CLI that passed 10/10 independent checks. Its 23 submitted tests passed inside Hermes and failed after moving the project because they used the original workspace path. Run the project’s tests from a fresh checkout before merging. These trials support supervised repair work at 64K. Unattended project builds and near-250K context still need evidence.

## Did local fine-tuning help?

Three fresh copies of the same library project received the same requests, seed, context and time limit. Each reported independent score below was checked from the published PR head, except the step-26 seed score.

| Qwen3.6-27B configuration | First request | Follow-up on the same PR | Owner handoff |
| --- | --- | --- | --- |
| Stock IQ3_S | 8/8 in 22m 14s | 15/15 in 5m 15s | Correct PR link on both requests |
| First local adapter, step 16 | 8/8 in 15m 20s | 15/15 in 5m 04s | Replies gave the branch name. The custom publisher supplied the links and tested commits. |
| Continued local adapter, step 26 | Unchanged seed, 4/8 after 8m 58s | No PR to update | The model requested missing files 60 times. Seven reads executed and the loop guard blocked 53 retries. |

Stock and step 16 each changed only the validator and its tests on the library PR. Step 16 had also missed publication on the separate snapshot task despite passing local checks. The results favor stock for this supervised workflow. Each library configuration received one attempt, and a 64K slot was sufficient for these cases. [Prompts, grader and replay steps](README.md).

The [December 5 matched 64K matrix](history/README.md) covers 28 GGUF configurations on the earlier profile. The [focused publisher guide](../hermes-agent/focused/README.md) covers the tool workflow used for the December 7 comparisons.

## December 8 matched repair with a session-trained adapter

We asked Hermes to fix a repeating color palette that went blank at its boundary, cover iterators and send the tested change upstream for review. Each configuration got one attempt on the same seed commit in its own disposable Gitea project. The prompt gave no tool names. We used the 65,536-token setup above. The untouched implementation passed 6/12 independent checks.

| Qwen3.6-27B IQ3_S configuration | Independent checks | Upstream handoff | Time to reply or stop |
| --- | --- | --- | --- |
| Stock | 12/12 on the PR | Linked issue and PR, correct link in final reply | 10m 15s |
| Earlier private adapter, step 16 | 12/12 in the working copy | No issue or PR. Operator stopped the attempt after it tried guessed credentials. | 8m 03s |
| New private adapter, nine steps from stock | 12/12 on the PR | Linked issue and PR, correct link in final reply | 12m 32s |

The new adapter trained on nine decisions from three successful Hermes sessions on two different projects. On the held-out repair it recovered from a rejected issue call and a PR referring to an unconfirmed issue number. Its 13 submitted tests passed on the published change, and seven failed on the original code. Stock submitted 16 passing tests, of which 11 failed on the original code. Both left upstream `main` at the seed commit.

The new adapter demonstrated the full workflow on this task. Stock reached the same result 2m 17s sooner. We continue to use stock as the supervised baseline. This comparison covers one Python repair at 64K.
