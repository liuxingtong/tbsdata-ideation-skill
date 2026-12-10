# Defect ledger: used, verified, rejected

Acceptance rule (all five, see SKILL.md §1): real defect; merged fix (`merged: true`); fixes the cause;
fits 2 CPU / 4096 MB / no network / no GPU; the buggy code fails 20 runs out of 20.

Every row below was checked against the issue and the fixing pull request, not against search results.

## Used

| Source | Defect | Fix | Task |
|---|---|---|---|
| redis-py #3847 | `release()` loses the token when cancelled, so the lease is never returned | PR #3900 merged | E-01 `lease-cancel-deadlock` (`run-34b536668e5f`) |
| jax #42939 | float used as a loop counter in `hyp2f1`, so float16 inputs never return | internal commit, PR #42940 applies the same fix | E-05 `series-truncation-stall` |
| sglang #41841 | releasing a tenant leaves the `batch_is_full` latch set, so an idle pool is never admitted again | PR #41872 merged (`a297cd3d`) | E-21 `admission-latch-stall` (`run-21f6fe8dec9e`) |
| moby #49227 | `inspect()` panics on a malformed record while holding the lock, so later calls block forever | PR #49228 merged | E-22 `lock-leak-on-error` (`run-7acfed95ef19`) |

## Verified, worth building, not built yet

| Source | Why it is worth building | Risk |
|---|---|---|
| coredns #8260 | non-reentrant RWMutex self-deadlock; an always-failing sink reproduces it | none, most deterministic of the batch |
| grpc-go #9393 | `Stop()` after `GracefulStop()` blocks on the server mutex; the check is "did it return in N seconds" | none, single-file `main.go` |
| systemd #44107 | sd-event ignores a pending source after rate limiting; can hang initrd | 60 lines of C, build only the `sd-event` subtree |
| redis #12290 | `XREADGROUP BLOCK` stuck after a consumer reconnects, 100% CPU, `PING` never returns | build redis, 3–5 minutes |
| duckdb #27737, #27559 | idle deadlocks in materialized CTE exchange and partition COPY; best reproductions of the batch | source build takes 40–90 minutes on 2 cores |
| huggingface_hub #4306 | `flock` fails on some filesystems, concurrent writers corrupt the same `.incomplete` blob | no ready script; patch `FileLock` |
| grpc-go #9330 | concurrent unary RPCs over a unix socket deadlock; took dockerd down once | probabilistic; needs small `SO_SNDBUF` and 512+ concurrency |
| deepspeed #7741 | checkpoint subprocess dies, `wait()` has no timeout, run hangs forever | write a fake process that never sets the event |

## Rejected

| Source | Reason |
|---|---|
| SGLang #45310, #56189; vLLM #44862; Megatron #1810; KubeRay #4272 | need GPU, multiple nodes or a real k8s operator |
| Envoy #41867, #48413; ClickHouse #120216 | cannot build in 2 cores / 4 GB / no network |
| containerd CVE-2026-53495; moby #53614 | need privileged mode and a real runc; #53614 has no merged fix |
| etcd #22184 (PR #22185), transformers #51433, jax #42748 | pull request closed **unmerged** — `merged: false` |
| etcd #20716 | closed as `not_planned` |
| pytorch #201560, #201295, #207712; openssl #31129 | open issue, no fix yet. Best shapes of the batch; revisit when merged |
| pytorch #129868 | closed without a code fix ("just use persistent_workers") |
| moby #49717 | the bug is in `_test.go`, not in the product |
| pytorch #130610; transformers #40731 | pure race, needs probability amplification, grading is unstable |
| ray #54007; pytorch gloo `split_group` | root cause in the C++ core, recompiling torch/ray is not viable |
| Kafka, PostgreSQL, MySQL, SQLite | do not use GitHub issues, so there is no issue-plus-PR pair |
| TiKV `deadlock in:title` | all bot-filed CI flakes |
| nginx; "CVE PoC" repositories | malformed identifiers, no upstream commit |

## Five questions before building anything

1. What is the defect, in one sentence?
2. Is the fix merged? Record the PR number and `merge_commit_sha` in `provenance.json`.
3. How small can the reproduction be while still fitting one container?
4. Which technique makes the failure deterministic: fixed interleaving, fake clock, injected failure, shrunken topology, or tightened parameters?
5. Is the check binary ("returns within N seconds", "inside tolerance") rather than "looks right"?

## E-O sources: "the existing method is not good enough"

For method-shaped tasks the source is an issue in which a real method loses - too slow, does not
converge, unsafe under a stated envelope, beaten inside a fixed budget - and a merged change shows a
better method exists. Search vocabulary: `too slow`, `scaling`, `fails to converge`, `outperform`,
`regret`, `budget`, `worse than`.

| Source | What it evidences | Pilot |
|---|---|---|
| scipy #19918 (enhancement: another derivative-free method) + the merged COBYQA addition (`scipy/optimize/_cobyqa_py.py` exists in main, verified 2026-12-10) | scipy's derivative-free offering was considered insufficient; a model-based DFO method was accepted upstream | `stages/e/budgeted-dfo` (E-O1) |

The instance family for an E-O task is ours; the source is genre evidence that the bar is attainable,
not code to port.
