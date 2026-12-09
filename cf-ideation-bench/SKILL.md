---
name: cf-ideation-bench
description: Use when authoring CosmosForge/TB200 tasks on an open benchmark that has no proven optimum (lane D, CVRPLib XL bottleneck routing). It covers the shape test that decides novel/difficult/agentic, the start/reference/gate arithmetic, the shipped-starter isolation rule, the four control roles, the anti-cheat grader, the four local gates, the local review loop, the receipt-to-ledger loop, and the pitfalls already paid for. Follow it once end to end; it is written to be executed, not browsed.
---

# Lane D: open-benchmark tasks (bottleneck routing)

## Map

You are building a batch of tasks on an open benchmark: the agent delivers one `plan.py`, the
platform scores a deterministic objective, and the gate sits between a shipped starter and our
reference.

**Use when** the benchmark publishes instances with no proven optimum, the objective is one scalar
the verifier recomputes, and a textbook solver does not already clear the bar.

**Do not use when** the optimum is known (that is an answer-matching task), the task needs network
or GPU, or a single textbook solver already clears the bar.

The sections are the work order, top to bottom. `Batch loop` drives the repeat; `Scale and
ceilings` says when to stop.

## What fails

`novel`, `difficult` and `agentic` judge the **problem class**, not the data and not the bar.
Measured on this lane:

| Shape | Verdict | Outcome |
|---|---|---|
| CVRPLib XL, minimise total distance | "textbook Clarke-Wright … exactly what a competent solver writes" | dead (D-01) |
| PACE 2025 minimum dominating set | greedy + prune named as the expected solution | dead (D-02) |
| CVRPLib XL, minimise the **longest single route**, shipped starter only optimises total distance | P0=0, P1=0 or 1 | alive (D-03 onward) |

The test is one sentence: **read the instruction, write a "normally good" heuristic, and see
whether it beats the gate.** If it does, the shape is dead and no amount of α tuning helps — the
gate is pinned between `start` and `reference`, and α only moves between 0.3 and 0.5.

What makes this shape alive is **a mismatch between the objective and the shipped starter**: the
starter is a textbook Clarke-Wright plus total-distance local search, while the task scores the
bottleneck. A sum-driven local search *refuses* the moves that lower the bottleneck, because they
raise the total distance. Write that sentence into `provenance.json` as `why_not_textbook`; if you
cannot write it, do not build the package.

## Suite mining

Where this lane's instances come from, and the five tests a suite must pass before any packaging.
Check them **by downloading and measuring**, never from an abstract or a README.

1. **No proven optimum.** The release paper or site says the values are best-known records, not
   optima (CVRPLib XL was issued for a best-known-solution challenge). A library that publishes
   proven optima, or that a strong open-source solver already solves to optimality, is disqualified
   before any task design.
2. **Instance-as-is with a deterministic score.** The objective is a scalar the verifier can
   recompute from the submitted file: integer distances, no wall clock, no randomness, no external
   service.
3. **Fits the grading box.** 2 CPUs, 4,096 MB, no network, no GPU. The reference must solve one
   instance in seconds to a couple of minutes, and the n×n distance matrix must fit in memory
   (about 4,500 customers is the practical ceiling for a Python list-of-lists).
4. **Enough instances for a batch.** Six per task (three public, three hidden) and twenty-plus per
   family, otherwise the batch stops after one task. Check how many instances exist before
   designing anything.
5. **A natural wrong-objective starter.** You must be able to ship a small, textbook-grade solver
   for a *different* objective than the one scored, in one file, with no network. If the only
   sensible starter already optimises the scored objective, the shape is dead on arrival.

Then run the shape test: download five to ten instances, write the starter and a "competent"
heuristic, and compare against the gate (`reference + 0.40*(start - reference)`). If the competent
heuristic clears the gate on most instances, the source fails the What-fails test and no packaging work will save it.

Candidate list for this lane, with outcomes (do not re-litigate the dead ones):

| source | status | note |
|---|---|---|
| CVRPLib XL (2026 set-21) | **alive** | bottleneck objective + total-distance starter; this lane's batch |
| CVRPLib X (n≤1,001) | backup | same interface as XL, smaller; more room for a textbook solver |
| PACE 2025 dominating set | dead | greedy + prune is the expected solution (`novel`/`difficult`/`agentic`) |
| QOBLIB, BOBILib, MPSPLib, fuzzy JSP | untested | listed in the lane plan; apply the five tests above first |

### Instances: id space, probing, selection

CVRPLib instance ids are the numbers in its download URL:
`https://galgos.inf.puc-rio.br/cvrplib/en/download/instance/<sid>`.

| sid range | family | customers |
|---|---|---|
| 286–385 | **XL** (2026 set-21, this lane's source) | 1,328–9,000+ |
| 175–245+ | X | 181–1,001 |

```powershell
python tools/tb200b/pipe_d.py pool --ids 287,288,289     # download + measure start/reference/gate
python tools/tb200b/pipe_d.py plan --tier 2000 --window 800 --min-gap 2 --min-margin 1.3
```

Each pooled instance stores `start`, `reference`, `gate`, `gap_pct`, `margin_pct`.
`gap_pct = (start-reference)/start` is how much room the task has; `margin_pct` is how far the
gate sits above the reference. Higher gap means a more meaningful task (the gate asks for 60% of
the gap). Use `min-gap 5` and `min-margin 3` when the pool allows; below `2 / 1` inspect by hand.
`gap_pct = 0` instances are degenerate and `build` refuses them.

**Pool numbers are a shortlist signal only.** They are measured with whatever engine existed when
`pool` ran; `build` re-measures the shipped bytes. After any engine change, re-pool before you
trust a margin.

**At most three tasks per instance set.** Different objectives count as different tasks, but a
fourth task on the same benchmark family reads as padding and invites a `novel` finding. When the
family runs out, change the objective or the benchmark — do not re-cut the same instances.

## Source audit

A candidate is not a source until it passes the admission test, and it has not been audited until
you have opened the bytes and reconciled them. Both happen before any package work.

**Admission test - one missing line stops the candidate:**

- **One deterministic scalar, recomputed by the verifier** from the delivered file, in seconds, on
  two cores: no clock, no network, no model at scoring time.
- **Instances you control**: they exist, or a fixed-seed generator you ship produces them, and
  there are enough of them for the batch you promised. Count them before designing anything.
- **No answer we could reuse as the gate**: a published optimum, a leaderboard value, or - on a
  defect task - the patch itself on an agent-visible path. If the number can be looked up instead
  of computed, the task measures lookup.
- **A licence that allows the use**, recorded as a string in `provenance.json`; when it is unclear,
  ship a generator and no upstream bytes.
- **A normally good heuristic cannot clear the gate.** Write that heuristic from the statement and
  measure it; if it passes, the shape is dead before packaging starts. What counts as "normally
  good" on this lane is in the mining section above.

**Audit the claim.** Every lane has had a task die because a source was taken at face value:

- **Does the grounding claim hold?** A best-known value quoted for a different objective; a "no
  proven optimum" taken from a 2019 paper; a fix PR closed unmerged. Read the primary artefact,
  not the summary.
- **Are the instances what the source says they are?** Count, size, distribution, units; every
  recomputed total matches the declared one. A header is a claim: reconcile totals across tables
  before trusting a column name.
- **Can the number be recomputed from the bytes we ship**, deterministically, on two cores?

**Record it, or it did not happen.** Download, count rows and fields, check ranges and determinism,
note the checksum or the generator command. A source you have not opened is `unverified`, and
`unverified` is not a candidate. `provenance.json` carries `source` (name, version, URL or DOI,
licence), `instances` (count, bytes), `conventions` (every rule the source leaves open - what is
free at time 0, ties, rounding - and where the reading comes from) and `measured`. Keep the
candidate ledger beside it: URL, accepted or rejected, why. A rejection written down once is a
source the next session does not pay for twice.

**Then the paragraph that earns `novel`**: why this is not the textbook problem. It belongs in
`provenance.json` under `why_not_textbook`, never in the instruction. If you cannot write it in one
paragraph, the source is a textbook problem with a reskin, and the reviewer will say so.

## Package

```powershell
$env:TB200_LEDGER='handoff/algo/ledger-d.json'
python tools/tb200b/pipe_d.py build --name <task> --tier "<range> customer" `
    --customers "<range>" --public <sid,sid> --hidden <sid,sid,sid> --check
```

The package tree (cloned from `handoff/algo/template-d/`):

```
instruction.md  README.md  task.toml
environment/{Dockerfile,.dockerignore,app/{plan.py,model.py,bench.py,instances.json,README.md}}
tests/{Dockerfile,test.sh,grade.py,truth.json}
solution/{plan.py,solve.sh}
authoring/provenance/{build_instances.py,provenance.json,raw/*.vrp}
authoring/evidence/{gate.json,controls.json,pipeline.json,roles/{alternative.py,naive.py}}
```

`--check` runs the alternative against every hidden instance and then the four gates. It also
removes `__pycache__`, deletes raw instances the task does not use, and renders the README table
from `gate.json`.

## Starter isolation

A local review rejected a package with one sentence: *"change `solve()` to call `_balance` and it
passes everything."* The generator had cut the reference at `def solve(`, which kept the balancing
stage inside the file shipped to the agent.

Rules:

1. Cut the reference at **`def _length(`** — neither `_balance` nor `_drain` may reach the image.
2. Replace the module docstring with a neutral one. The original said "Reference answer … Stage 2",
   which is a hint.
3. Ship only the total-distance `solve()`, and say in the instruction that it optimises the total
   distance, not the scored objective.

`alternative.py` is regenerated from the same head every build. Never hand-edit it and skip the
calibration: one package claimed 1882/2906/4907 in its README while the files produced
2342/2984/5247.

## Grader and isolation

- `solve()` receives exactly five keys: `id`, `points`, `demands`, `capacity`, `max_routes`.
  Public instances additionally carry `gate` and `reference` for `bench.py`; graded ones do not,
  and the instruction must say so.
- Read `truth.json` into memory, then `unlink` it. The parent recomputes every route length and
  the maximum; never trust numbers reported by the submission.
- Run the submission in a child that drops to uid 65534 (`setgroups([])`, `setgid`, `setuid`);
  if the drop fails, fail closed.
- `chmod 700` the reward directory before the child starts.
- Send child stderr to a temporary **file**, never a pipe (a daemon can hold the pipe open).
- Deterministic: integer distances, no clock, no randomness. One process for all hidden
  instances, 600 s total.

## Control roles

| Role | What it must be | Expected reward |
|---|---|---|
| `reference` | `solution/plan.py` | 1 |
| `alternative` | same construction, **different acceptance rule** (first-improvement drain) | 1, ≤ gate on every hidden instance |
| `naive` | laziest legal plan (nearest neighbour / first fit) | 0, at least 25% worse than reference |
| `empty` | submit nothing | 0 |

The alternative sometimes beats the reference (D-11: 1,408 vs 1,432). That is fine and is good
independent evidence that the bar is reachable.

## Gate and calibration

```
gate = floor(reference + 0.40 * (start - reference))    per instance
```

- `start` — the longest route produced by **the file you ship** as `environment/app/plan.py`.
- `reference` — `solution/plan.py`: same construction, plus a bottleneck-aware balance search.
- Hard constraints: `gate ≥ reference` (the reference must pass its own bar), `naive` at least
  25% worse than `reference`, and `alternative` at or below `gate` on **every hidden instance**.
  `build` refuses a package whose alternative misses any hidden gate.
- Every published number (README table, instruction range, `max_routes`) is rendered from
  `authoring/evidence/gate.json`; never retype it.

**The switch date is D-15, not today's rebuild.** Ten tasks were booked before 2026-12-09 evening
(D-03, D-04, D-05, D-08, D-09, D-10, D-11, D-12, D-13, D-14): they shipped
`start + 0.40 * (reference - start)`, and they **keep that bar**. Do not rebuild one of them just to
move it onto the new direction - a rebuild costs the slot's evidence, re-runs the controls against a
different bar, and can turn a passing alternative into a failing one. Rebuild an old task only when
that task has its own fix to make. From D-15 on, every new package uses the line above and records
`formula_direction: "reference_anchored"` in `gate.json`; the old ten record `"trivial_anchored"`.
`python tools/tb200b/gate_audit.py` tells you which is which from the numbers.

## Instruction and docs

Write in the instruction: the problem, the five-key schema, legality (capacity per route, every
customer exactly once, at most `max_routes` routes), the objective (rounded Euclidean length of the
longest route; total distance not scored), a self-contained deliverable using only the standard
library, the 28,800 s budget and no network, the gate formula, "all hidden instances at or below
the bar", and that grading is deterministic.

- Do **not** write how many instances exist ("the three public instances" once disagreed with the
  two actually shipped) and do not name the reference algorithm.
- README needs `## Difficulty` (real or synthetic data, and who does this in the real world),
  `## Reference solution`, `## Verification`; every number comes from `gate.json`.
- `task.toml`: `schema_version="1.4"`, `artifacts=[{source="/app/plan.py"}]`, `[agent] user="root"`,
  `timeout_sec=28800.0`, `[metadata] expert_time_estimate_hours`, and both `[environment]` and
  `[verifier.environment]` with `cpus=2, memory_mb=4096, storage_mb=4096, gpus=0,
  network_mode="no-network"`.

## Local gates

```powershell
python tools/tb200b/pipe_d.py check handoff/algo/stages/d/<task>
```

| Gate | Pass condition |
|---|---|
| controls | reference 1, alternative 1, naive 0, empty 0, through the real `grade.py` |
| preflight | 0 errors (structure, TOML, every Dockerfile COPY source exists) |
| operators lint | 0 GUARD |
| visibility | no truth or labels on any agent-visible path |

Or run the packaged entry point (same command, exit code 0 means ready):

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File skills\cf-ideation-bench\verify.ps1 <task>
sh skills/cf-ideation-bench/verify.sh <task>
```

## Local review

```powershell
python tools/tb200b/local_review.py <pkg> --slot D-<NN> --timeout 45 --json <out>.json
```

It runs `format,oracle-nop,rubrics` on `36.103.236.101` and answers in minutes. Use it as the
debug loop; the cloud rubrics queue is 2–5 hours.

- `--slot` must differ from the package directory name.
- The wrapper's poller returns `state=unknown`; read the real result with
  `cf local results <run> --output json` over the same SSH channel.
- If the review returns `state=done`, `error=1` and `NonZeroAgentExitCodeError`, the **reviewer's
  own shell** rejected a command (for example `rm -rf`). That is a service failure, not a package
  defect: rerun under a new slot.

A green local review means the package is ready; the counted receipt still comes from a platform
run, so submit from the lane root:

```powershell
python tools/tb200b/pipe_d.py submit handoff/algo/stages/d/<task> --label algo-d-b<N> --slot D-<NN>
```

Use a label that has **never been used**. `send.py` reuses the RUN_ID stored in
`<label>-review.txt` whenever that file exists, so a reused label books yesterday's run and never
requests a review. After submitting, confirm the run belongs to today's folder:

```powershell
$py = "$env:TEMP\tb200b-cf-0713\Scripts\python.exe"
& $py -B tools/tb200b/cf_lane_b.py results <run> --output json
```

`tasks[0].task_id` must read `<today's folder>/<task>`.

## Submit, receipt, ledger

```powershell
python tools/tb200b/pipe_d.py receipts     # poll in-flight runs; passing ones become entries
python tools/tb200b/pipe_d.py status       # gates / platform run / counted per package
```

Counting rule: `format`, `oracle-nop` and `ngrams` passed, `rubrics` has **P0=0 and P1≤2**
(`scope` ignored), and there is a run id from a platform folder review. A local review never counts
as the receipt: that host has no ngrams corpus, so `ngrams` errors there instead of passing
(D-12 and D-14 are booked that way and carry `evidence_missing: ngrams` until a folder review
settles them).
P0 is the nine hard criteria (`scientifically_grounded`,
`essential_difficulty`, `well_specified`, `solvable`, `verifiable`, `anti_cheat_robustness`,
`deterministic_reproducible`, `task_security`, `solution_quality`); `difficult`, `novel` and
`agentic` count as P1.

`handoff/algo/ledger-d.json` holds one entry per counted task (slot, task, run, p0, p1, note).
`in_flight[].platform_runs` is a list: when a slot is resubmitted, keep the old run with a note
about which bytes it graded, so "fixed and resubmitted" stays auditable.

## Batch loop

`tools/tb200b/pipe_d.py` is the whole loop; do not hand-roll it.

```powershell
$env:TB200_LEDGER='handoff/algo/ledger-d.json'
python tools/tb200b/pipe_d.py pool --ids 341-360          # download, then measure start/ref/gate/gap
python tools/tb200b/pipe_d.py plan --tier 3000            # pick 3 hidden + 3 public from unused ids
python tools/tb200b/pipe_d.py build --name <task> --tier 3000 --customers "2,900-3,100" `
    --public <sid,sid,sid> --hidden <sid,sid,sid> --check
python tools/tb200b/pipe_d.py submit handoff/algo/stages/d/<task> --label algo-d-b<N> --slot D-<NN>
python tools/tb200b/pipe_d.py receipts                    # poll runs in flight, record the passes
python tools/tb200b/pipe_d.py status                      # four gates / platform run / counted or not
```

- `plan` reads every package's `provenance.json` and excludes ids already used; the three with
  the widest margin become the hidden set.
- `build` measures the alternative against all hidden instances and **refuses to emit a package
  if any one of them clears the gate**. It also clears `__pycache__`, deletes `raw/*.vrp` the
  instruction never mentions, and renders the README table from `gate.json`.
- Only the lane root calls the submitter. One label per batch, one slot per task.
- `in_flight[].platform_runs` is a **list**: when a slot is re-submitted, keep the old run and what
  bytes it reviewed, otherwise the repair loses its own evidence.

## Receipt failures

| Failed item | Look at first | Fixable? |
|---|---|---|
| `difficult` / `novel` / `agentic` | Which method the reviewer says clears the gate | No — shape level. Keep as a P1 remnant, do not resubmit |
| `well_specified` | Instruction numbers vs truth, key counts, instance counts, `max_routes` provenance | Yes |
| `essential_difficulty` | Whether the task is "one pass and done" | Usually travels with the three above |
| `anti_cheat_robustness` / `verifier_execution_isolation` | uid drop, chmod 700, stderr to file, when truth is unlinked | Yes, in the grader |
| `deterministic_reproducible` | Any clock, RNG or float accumulation | Yes — fix seeds, use integer distances |
| `solvable` / oracle not 1 | Re-run the shipped bytes locally first | Yes, usually resources or contract |
| `task_security` | Truth, labels or keys inside the image | Yes |
| Only `format` / `oracle-nop` fail | Archive layout, task name, timeouts | Yes |

Queueing 2-5 hours per review is normal. **If the only remaining failure is `difficult`, do not
resubmit** — a second run will not change a shape verdict and costs a slot.

## Scale and ceilings

- Building one task takes 5-50 minutes on a shared machine: 1,400-3,600 customers about 5-15
  minutes, 5,000+ about 25-50. CPU contention can double or quintuple the wall clock.
- The grading environment is 2 cpu / 4096 MB. The reference must finish six instances in a few
  hundred seconds; at ~9,000 customers a Python distance matrix is already near the memory limit,
  so **stay under 4,500 customers** unless there is no alternative.
- `timeout_sec = 28800`; whatever the instruction promises must match the toml.
  `expert_time_estimate_hours` is mandatory. `--k8s` only holds when cpus <= 2 and mem <= 4096.
- **Known ceilings, do not retry:** a total-distance objective or a minimum dominating set is
  cleared by the textbook solution, so `novel` and `difficult` both fail; tuning alpha cannot
  save `difficult` (alpha lives in 0.3-0.5 and the gate must stay at or above your own reference);
  writing a stronger reference per task works but turns an hour into a day, so at batch scale
  treat `difficult` as an accepted P1 remnant.

### What this lane cannot promise

1. **`difficult`.** A competent one-shot heuristic can capture 60% of the gap. Suppressing it
   needs a much stronger reference, which turns a one-hour task into a one-day task. `difficult`
   is counted as P1 here (P1≤2 still passes).
2. **`novel` / `agentic`.** After a dozen tasks of the same family, a reviewer may call it the
   same problem again. The only real fix is changing the objective or the benchmark.
3. **Reviewer variance.** The same shape got P1=0 on D-08 and P1=1 on D-05.
4. **Throughput.** Instance supply is the ceiling: see `references/instances.md` for the current
   inventory. XL is nearly used up — after the engine fix, twelve re-pooled leftovers sat at
   0.3–1.5% margin, so only a few more tasks are worth building. X (n≤1,001) can carry a few more,
   but a textbook solver gets closer on small instances.

## Pitfalls

| Symptom | Cause | Fix |
|---|---|---|
| "change `solve()` to call `_balance` and it passes" | starter kept the balancing stage | cut at `def _length(`, neutral docstring |
| README and gate numbers disagree with the files | alternative edited without recalibration | regenerate roles, measure the shipped bytes |
| reward flipped from 0 to 1, ctrf replaced | child ran as root | uid 65534, chmod 700, stderr to a file |
| `well_specified` fails | `bench.py` passes 7 keys, `grade.py` passes 5 | both pass the same five keys |
| `well_specified` / `instruction_clarity` fail | instruction states an instance count | never state counts |
| a method is judged infeasible and the run dies | fleet cap taken from the starter alone | `max_routes = max(start, ref, alt, naive route counts)` |
| 7,000-customer build eats 3 GB and thrashes | full savings list and full insertion scan | neighbour-pair savings, `heapq.nsmallest`, hybrid scan |
| `IndexError`, or a customer disappears | `pos`/`route_of` out of sync after a move | `sync()` the touched routes; no cross-route swaps |
| gate equals start | degenerate instance | exclude `gap_pct = 0`, build refuses it |
| receipt grades old bytes | the run was queued before the fix | record the bytes; resubmit and keep the old run |
| local review says `state=unknown` | wrapper poller is broken | `cf local results <run> --output json` |
| console raises `UnicodeEncodeError: gbk` | Chinese rubric text printed to a gbk console | set `PYTHONIOENCODING=utf-8`, or write to a file |
| `ngrams` fails | upstream scaffolding copied verbatim | copy the interface contract, write the prose yourself; keep overlap under 0.10 |
| reviewer rejects "two orders of magnitude" / calls the comparator not independent | README overclaims and hides the alternative's numbers | render the alternative's measured value per held-out instance into the table; say "same construction, different acceptance rule", never "independent" |
| reviewer finds the shipped starter needs 7.75 GB on the largest public instance | the starter built all-pairs Clarke-Wright savings | above 4,000 customers the starter must use the neighbour-pair variant, exactly like the reference; keep public instances below ~6,000 |
| reviewer contradicts "every instance is 94-100% loaded" | the claim was hand-written | compute fleet utilisation from the raw demands and render the real range; also state whether the data are real or synthetic |

## Checklist

Six mechanical checks, not four (see `handoff/algo/prompts/COMMON.md`, Mill): the reference runs twice and must agree with itself, the no-op/empty submission fails, **every trap fails**, every alternative passes, the naive route fails by at least 25%, and the `gate.json` formula matches `instances[].gate`. If a natural baseline clears the gate, discard the task - do not raise alpha.

- [ ] Sealed right after the receipt: `python tools/tb200b/archive_lane.py seal <pkg> --run <run-id> --p0 <n> --p1 <n>`, then `check` reports no drift. A repair needs a new run id and a new seal; `build` only bundles ready/reviewed packages.

Run this top to bottom; each line has a command or a file to open.

- [ ] The suite passes the five tests in `Suite mining`; the instances you plan to use are absent from every
      package's `provenance.json`.
- [ ] `plan` returns six instances; the hidden split carries the three largest margins.
- [ ] `build --check` exits 0 (it refuses if the alternative misses any hidden gate).
- [ ] `environment/app/plan.py` contains no `_balance`/`_drain` and has a neutral docstring.
- [ ] `gate.json`, the README table and the instruction's ranges agree (all rendered, not typed).
- [ ] `tests/grade.py`: five keys, truth unlinked, uid 65534, chmod 700, stderr to a file.
- [ ] four gates green: `verify.ps1 <task>` exits 0.
- [ ] local review shows no failing checks, or only `difficult` / `novel` / `agentic`.
- [ ] submitted under a never-used label; `tasks[0].task_id` carries today's folder.
- [ ] `receipts` run; the entry (or the repair note) is in `ledger-d.json`.

## References

- Pipeline and baked-in rules: `handoff/algo/PIPELINE-D.md`
- Instance inventory and sid map: `references/instances.md`
- Receipt evidence and boundaries: `references/evidence.md`
- Sibling skills: `skills/cf-ideation-record/SKILL.md` (lane C), `skills/cf-ideation-issue/SKILL.md`
  (lane E)
