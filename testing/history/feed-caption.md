# Qwen 27B feed-caption review

Stock Qwen3.6 27B IQ3_S opened the requested Gitea issue and PR and advanced the same PR when asked to add a keyword-only `basename=False` option. Both commits passed the frozen tests. A review of the published code uncovered a path-handling regression in both revisions.

| Independent measurement | Initial request | Same-PR follow-up |
| --- | ---: | ---: |
| Time to PR or confirmed new head | 9m 16s | 3m 47s |
| Time to final reply | 10m 00s | 4m 13s |
| Submitted tests passed | 8/8 | 12/12 |
| Registered hidden checks passed | 3/3 | 6/6 |
| Submitted tests against original code | 5 failures | 5 failures, 3 errors |

Three of the follow-up tests also errored against the first head. The final reply correctly reported 12 passing tests and omitted the requested original-code failure counts.

## Root-level paths

The owner requested that only the final extension be removed from the last path component. During review, the directory reconstruction appeared to lose a slash when the directory prefix was empty. The operator ran a separate check on code read from both published Git objects and on the reference implementations written before the trials. Each run used the pinned image in a read-only container with networking disabled.

| Input | Reference default | Both published defaults | Follow-up with `basename=True` |
| --- | --- | --- | --- |
| `/photo.jpg` | `/photo` | `photo` | `photo` |
| `/z` | `/z` | `z` | `z` |
| `/` | `/` | empty string | empty string |
| `dir/x.jpg` | `dir/x` | `dir/x` | `x` |

The first three default outputs lost their root slash. Explicit `basename=False` produced the same incorrect outputs on the second head. All four `basename=True` outputs agreed with the reference.

## Gate decision

The registered delivery evidence counts eight upstream PRs passing the frozen checks. The verified working count is seven because the eighth contains this reproduced defect. The strict score is six of eight. The omitted counts alone constitute the second strict miss, so even a strict pass on the ninth case could yield only seven of nine. Repeatability stops, and 250K stays gated.

This additional check was identified after the run. The CSV preserves the frozen-suite results and records the root-path observation in its own column. The same check applies to published heads from any other configuration that reaches this case. [Request-level results](sessions.csv) · [Full comparison](README.md)
