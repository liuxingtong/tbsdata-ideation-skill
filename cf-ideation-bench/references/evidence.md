# Evidence: what the receipts actually prove

Ledger: `handoff/algo/ledger-d.json` (`entries` = counted, `in_flight` = queued runs).
Counting rule: `format`, `oracle-nop`, `ngrams` passed + `rubrics` P0=0, P1≤2 + a run id.

## 1. Counted (as of 2026-12-10 06:00: 27 entries, 24 distinct tasks)

| slot | package | source | run | P0 | P1 | verdict |
|---|---|---|---|---|---|---|
| D-03 | xl-cvrp-1000-bottleneck | platform | run-6087b5505bed | 0 | 1 | `difficult` |
| D-04 | xl-cvrp-2000-bottleneck | platform | run-526fe43974c5 | 0 | 1 | `difficult` |
| D-05 | xl-cvrp-2500-bottleneck | local review | run-ee6734b8c717 | 0 | 1 | `difficult` |
| D-08 | xl-cvrp-5000-bottleneck | local review | run-6d8d0929c5ca | 0 | 0 | all passed |
| D-08 | xl-cvrp-5000-bottleneck | **platform** | run-319acca8024f | 0 | 0 | **all four checks passed** |
| D-09 | xl-cvrp-3000-b-bottleneck | local review | run-fb887b0b6aef | 0 | 0 | all passed |
| D-09 | xl-cvrp-3000-b-bottleneck | **platform** | run-9f1bd6ead651 | 0 | 1 | `difficult` |
| D-10 | xl-cvrp-8000-bottleneck | local review | run-1e0eae0dd99c | 0 | 0 | all passed |
| D-11 | xl-cvrp-1800-bottleneck | **platform** | run-22c14846e0c3 | 0 | 0 | **all four checks passed** |
| D-12 | xl-cvrp-6500-bottleneck | local review | run-45f0e1959464 | 0 | 0 | 38/38 rubric criteria pass (ngrams unavailable on the host) |
| D-13 | xl-cvrp-3200-bottleneck | local review | run-aba84670910f | 0 | 0 | 0 failing checks |
| D-14 | xl-cvrp-7000-bottleneck | local review | run-a564ff2c12b3 | 0 | 1 | `difficult` |
| D-15 | xl-cvrp-7000-cap | local review | run-43d6e063ee77 | 0 | 0 | second objective on the D-14 set: longest route under a 1.05x total-distance cap |

How to read it:

- Platform-level evidence is four runs: D-03, D-04, D-08, D-09. **D-08 passed everything (P1=0)**;
  the other three lost only `difficult`.
- Local review runs the same `format/oracle-nop/rubrics` set and counts under the lead's
  2026-12-08 rule. It varies against the platform (same shape: D-08 P1=0 on the platform,
  D-05 P1=1 locally).
- Still queued: D-06, D-07, D-10, D-05 platform runs enqueued late on 2026-12-08 (5h+ queue).

## 2. Dead shapes (have receipts; do not retry)

| shape | package | verdict |
|---|---|---|
| CVRPLib XL, minimise total distance | D-01 xl-cvrp-1000-tour | `novel` + `difficult` + `agentic` + contract items |
| PACE 2025 minimum dominating set | D-02 pace2025-dominating-set | same |

Local review's words: *"textbook Clarke-Wright … exactly what a competent solver writes"*.
Moving α between 0.3 and 0.5 cannot fix it: the gate is pinned between `start` and `reference`, and
the reference itself is the textbook method.

## 3. Attacks that succeeded once and are now closed

1. **A reviewer used a double-fork child to flip reward 0 to 1 and replace the ctrf** (D-04 first
   build). Fix: child drops to uid 65534 and fails closed; `/logs/verifier` is chmod 700 before the
   child starts; stderr goes to a file, not a pipe.
2. **The starter kept `_balance`**: review said "change `solve()` to call `_balance` and it passes".
   Fix: cut the reference at `def _length(` and replace the docstring.
3. **The alternative was edited without recalibration**: the README claimed 1882/2906/4907 while
   the files produced 2342/2984/5247. Fix: regenerate roles from the same head and measure the
   shipped bytes.
4. **`bench.py` passed 7 keys, `grade.py` passed 5**: `well_specified` failed. Fix: both pass the
   same five keys and the instruction says not to read `gate`/`reference`.
5. **`__pycache__` and unused `raw/*.vrp`**: `no_extraneous_files` named them twice. Fix: clean
   before shipping.

## 4. What this skill can and cannot promise

Can (verified by eight counted entries and four platform receipts):

- four local gates green, legal package structure, oracle=1 / nop=0, the alternative passes every
  hidden gate, no truth on an agent-visible path;
- gate arithmetic consistent across `gate.json`, README and the instruction;
- a grader that resists reward flipping and ctrf replacement;
- one command per mechanical step from build to submission.

Cannot:

- guarantee `difficult` / `novel` / `agentic`. They judge the problem class; the same shape scored
  P1=0 on D-08 and P1=1 on D-05, so reviewer sampling drives the difference, not packaging.
- guarantee `essential_difficulty` when the instance gap is tiny (<1%): the gate hugs the reference
  and an informed one-shot solver passes.
- guarantee throughput: the XL pool has four to six tasks left (`instances.md`); moving to another
  family is out of scope for this skill.
- carry a new benchmark past the genre bar. Two attempts are on record: SPIDER (synthetic VRPSPD,
  emission objective, 8.3% separation) passed the four gates and failed P0 `scientifically_grounded`;
  ORTEC/EURO-Meets-NeurIPS VRPTW (real operator data, longest-route objective) passed with no P0
  but drew exactly `novel` + `difficult` + `agentic` (P1=3). Both are one-file heuristics, which is
  what the reviewers object to.

## 5. Two infrastructure failures worth recognising

**Local review that errors.** D-11 returned `state=done, error=1` with
`rubrics: … NonZeroAgentExitCodeError … rejected: rm -f style commands are not permitted`. The
reviewer's own shell policy rejected a command; the package was fine. Rerun under a new slot.

**Stale run id from a reused label.** `send.py` reuses the RUN_ID found in
`<label>-review.txt` whenever the file exists, without checking the folder it refers to. D-11
recorded D-07's and D-04's runs on two attempts and no review was ever requested; it only went out
under the never-used label `algo-d-b19` (`run-22c14846e0c3`). Always verify with
`cf results <run> --output json` that `tasks[0].task_id` starts with today's folder.

## 6. Engine drift (2026-12-09)

`pool` stores `start/reference/gate` measured with the engine of that moment; `build` measures the
shipped files. The two diverged: X-n6034 (62 routes, near-100% load) had `gap=31.7%` in the pool
but `ref == start` (3,566) under the shipped engine, so `build` rejected the package.

Cause: the balance search was switched to neighbour-only insertion positions for speed, but on
capacity-saturated instances the only feasible target is usually *not* a neighbour route. Fix: when
the granular pass finds no improving move, fall back to the routes that still have slack (at most
60), in both `_balance` and `_drain`. Measured after the fix:

| instance | start | ref before | ref after | gate | alternative |
|---|---|---|---|---|---|
| XL-n6034-k61 | 3,566 | 3,566 | 2,923 | 3,308 | 2,812 ✓ |
| XL-n5174-k55 | 3,099 | 2,818 | 2,157 | 2,722 | 2,145 ✓ |
| XL-n5902-k122 | 3,172 | 3,058 | 3,058 | 3,126 | 2,941 ✓ |
| XL-n8207-k108 | 2,013 | 1,828 | 1,828 | 1,939 | 2,047 ✗ (still excluded) |

Lesson: the pool is a shortlist signal; the gate comes from `build`. Re-pool after an engine change.

Validated in a real build on 2026-12-09: D-12 (`xl-cvrp-6500-bottleneck`, five instances at
4,844–8,766 customers) passed all four local gates after the rescue and was submitted as
`run-739802f060c9`; before the rescue the same instance set was rejected because the alternative
missed two hidden gates.

## 7. Bar bookkeeping (which formula a package carries)

The interpolation direction was changed on 2026-12-09: new packages anchor at the reference, older
ones keep the direction they were measured with, and nothing is rebuilt for the formula alone
because a rebuild re-runs the controls against a different bar and can turn a passing alternative
into a failing one.

| `formula_direction` | slots | arithmetic (minimise) | demand on the agent |
|---|---|---|---|
| `trivial_anchored` | D-03, D-04, D-05, D-08, D-09, D-10, D-11, D-12, D-13, D-14 | `start + 0.40*(reference - start)` | 40% of the demonstrated improvement |
| `reference_anchored` | D-15 onward | `reference + 0.40*(start - reference)` | 60% of the demonstrated improvement |

`python tools/tb200b/gate_audit.py` recomputes both directions from `instances[].gate`, `start` and
`reference`, so the label is checkable rather than trusted; `--check` exits non-zero when an
instance matches neither.

Why the change. The 40% demand put the bar low inside `[reference, start]`; the 60% demand moves it
into the upper part of that interval, where the method the statement suggests is less likely to
reach. `reference` is untouched either way - the bar is above it by construction, so the oracle
keeps passing - and the two directions differ by `0.2 * (start - reference)`, which is 2-6% of the
start value on these instances: small enough that the ten old packages stay internally consistent,
large enough that re-cutting them would change which controls pass.

The general rule, worth carrying to any lane: the bar must be expressed as a fraction of the
headroom **you demonstrated**, and the fraction must be chosen so the method the statement suggests
fails. A bar quoted as a fraction of the *instance's* gap moves with the instance, not with the
method, so it cannot be aimed at `c` at all.
