# Historical workflow

Historical examples and package-specific commands; use the current skill and author contract for new tasks.

---
name: cf-ideation-bench
description: Use when sourcing scientific optimisation tasks from open benchmarks (lane D).
---

# Lane D: open-benchmark tasks (bottleneck routing)

## Map

All four lanes produce scientific optimisation tasks. The lane identifies the source.

Use a documented model, meaningful constraints and a measured objective under an explicit budget. Choose the required artifact to fit the problem. For reusable methods, grade on held-out instances. The reference and an independent alternative must pass; the strongest cheap baseline must fail.

Record the scientific seed: original paper, dataset, benchmark family or upstream issue, plus its underlying problem. Check this identity across lanes. Related sources describing the same problem share a seed. New random seeds, sizes and parameter settings are variants. Similar task types from independent scientific sources are allowed.

**Source.** An open scientific benchmark or instance family. Measure the public solver under the task budget before setting the gate.

Start with **Suite mining**, then **Source audit**, **Control roles** and **Gate and calibration**.

## What fails

`novel`, `difficult` and `agentic` judge the **problem class**, not the data and not the bar. The
reviewer reads the instruction, forms a picture of the method it suggests, and asks whether that
method is enough. That is a test you can run before paying for a review: write the "normally good"
heuristic from the instruction alone and score it against the bar. Measured on this lane:

| Shape | Verdict | Outcome |
|---|---|---|
| CVRPLib XL, minimise total distance | "textbook Clarke-Wright … exactly what a competent solver writes" | dead (D-01) |
| PACE 2025 minimum dominating set | greedy + prune named as the expected solution | dead (D-02) |
| CVRPLib XL, minimise the **longest single route**, shipped starter only optimises total distance | P0=0, P1=0 or 1 | alive (D-03 onward) |

### Where difficulty can come from

The agent is handed three things: an **interface** (what it may change), an **objective** (what is
scored) and an **information set** (what it is told). A task is hard when one of the three is
misaligned with the others, and each misalignment is a separate lever:

| misaligned | the agent has to | what it buys |
|---|---|---|
| objective | notice the decent method optimises the wrong scalar, then run a search that accepts the moves the first one refuses | `difficult`, and `novel` when the benchmark canonically scores the other scalar |
| interface | work inside a constraint the textbook method would quietly lift (fixed fleet, fixed budget, fixed schema) | `difficult`; the natural move is unavailable |
| information | discover a rule from feedback instead of reading it | `agentic`; the only lever that moves it |

The first two are mining-time decisions. The third is a property of the deliverable format, so it is
out of reach while the task ships as one editable file (see `Scale and ceilings`).

What makes this lane's live shape work is the first lever, and it can be written in one sentence:
the starter is a textbook Clarke-Wright plus total-distance local search, while the task scores the
bottleneck. A sum-driven local search *refuses* the moves that lower the bottleneck, because they
raise the total distance. Write that sentence into `provenance.json` as `why_not_textbook`; if you
cannot write it, you have a textbook problem with a reskin and the reviewer will say so.

### The band, measured

The bar's job is to separate the stock solver from the specialist method, so the number to measure
first is `b - r`: install one public solver, give it the task's own budget, and see how far apart
the two land. Measured on `xl-cvrp-1000-bottleneck` with OR-Tools 9.15 (routing + binary search on
the bottleneck, 300 s per instance):

| instance | fleet | reference `r` | bar `g` | OR-Tools `b` | band `b - r` | verdict on the stored bar |
|---|---:|---:|---:|---:|---:|---|
| XL-n1188-k96 | 98 | 2062 | 2231 | 2136 | 74 (3.6%) | **too high** - the stock solver clears it |
| XL-n1561-k75 | 75 | 2156 | 2275 | no feasible find | ~26 (1.2%) | too narrow to be stable |
| XL-n1328-k19 | 19 | 2936 | 3329 | 3407 | 471 (16%) | fine |
| XL-n1281-k29 | 29 | 1775 | 2119 | 2301 | 526 (30%) | fine, room to tighten |

Read it this way:

- **Band width is the difficulty budget, and it is a property of the instance, not of alpha.** The
  bar can only be moved inside the band; moving it outside either lets the stock solver through or
  makes the task unfair to everyone.
- **Fleet size predicts the width** on this family. Many short routes (75-98) leave no slack: the
  longest route is pinned near `max(2*d(0,i))`, so the band collapses to 1-4% and the bar is decided
  by rounding noise. Few long routes (19-29) leave 16-30%, because balancing has room to move load
  between routes. Prefer small fleets; treat a 60+ route instance as band-tight until measured.
- **Below 2% the task is fragile**, 2-5% is usable if every hidden instance clears it, above 5% is a
  real design. A band that collapses on one hidden instance costs a rebuilt package, so measure
  before `build`, not after.
- Two of the four stored bars were wrong in opposite directions on the same package - which is why
  the bar is computed per instance and audited, never assigned once per task.

## Suite mining

Download and audit the primary release: model, data, licence, objective, constraints, dimensions and source identity. Benchmark variants belong to one scientific seed.

1. Choose a scientific objective and a deliverable that actually tests it. A known optimum does not disqualify a task: distinguish looking up a number from constructing a feasible solution or checking a valid certificate.
2. Recompute the objective and constraints independently. State tolerances and budgets. Use appropriate resources; the legacy VRP template's size and memory limits are not universal rules.
3. For reusable-method claims, freeze independent evaluation instances before measuring methods. A single documented record may support a static-solution task but not a broad generalisation claim. Do not require six instances merely to fill a template.
4. Compare the reference, an independent alternative, a competent short heuristic and a suitable stock solver. The strongest cheap control must fail the declared aggregate pass rule; no universal 2% gap applies.
5. A starter for the wrong objective is optional. Also test a cheap solver for the correct objective so the task cannot pass solely because the starter is deliberately weak.
6. Published synthetic benchmarks are admissible when their model and assumptions substantiate the scientific claim. Record generated versus measured quantities honestly. New generator seeds or problem sizes are variants, not independent sources.

The historical CVRP template below is a case study, not the definition of lane D. If a stock solver already clears the gate, stop that task shape; changing the objective requires a scientific reason, not just a lower pass rate.

**Supply, not skill, sets throughput.** A family yields roughly `objectives × 3` tasks: at most
three per instance set, and only as many objectives as genuinely change what the solver must do.
Instances are cheap - download, measure, done. Non-canonical objectives are the scarce input, so a
family is exhausted when it runs out of objectives, not when the instance list runs out. When that
happens, change the benchmark; re-cutting the same instances under a cosmetic objective change reads
as padding.

Candidate list for this lane, with outcomes (do not re-litigate the dead ones):

| source | status | note |
|---|---|---|
| CVRPLib XL (2026 set-21) | **alive** | bottleneck objective + total-distance starter; 24 tasks, the lane's batch |
| CVRPLib X (n≤1,001) | backup | same interface as XL; screened margins 0–1.4%, mostly flat |
| PACE 2025 dominating set | dead | greedy + prune is the expected solution (`novel`/`difficult`/`agentic`) |
| QOBLIB | dead | ten classes, mostly small or classic (VRPTW n=20, LABS, degree/diameter, subset sum) |
| FrontierCO FJSP | dead | max machine load ≈ makespan, so the wrong-objective story is false |
| FrontierCO CPMP | dead | hard instances are 52k–498k customers, outside the 4 GB / 600 s box |
| FrontierCO CFLP | dead | demands may be split across facilities (a transport problem); single-assignment modelling is infeasible |
| SPIDER VRPSPD | dead | synthetic factorial design → P0 `scientifically_grounded`, though the emission objective separates by 8% |
| ORTEC / EURO-Meets-NeurIPS VRPTW | blocked | real data, no P0, but a one-file heuristic draws `novel`+`difficult`+`agentic` (P1=3) |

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
`gap_pct = (start-reference)/start` is how much room the task has; `margin_pct` is how far the bar
sits above the reference. Higher gap means a more meaningful task (the bar asks for 60% of the gap).
Use `min-gap 5` and `min-margin 3` when the pool allows; below `2 / 1` inspect by hand.
`gap_pct = 0` instances are degenerate and `build` refuses them.

**A cached measurement is a claim about an engine that no longer exists.** `pool` records whatever
engine existed when it ran; `build` re-measures the shipped bytes. After any engine change, re-pool
before trusting a margin.

**At most three tasks per instance set.** Different objectives count as different tasks, but a
fourth task on the same family reads as padding and invites a `novel` finding.

## Source audit

A source is a claim; an admitted source is a claim you have reconciled against bytes. Both happen
before any package work.

**Admission test - one missing line stops the candidate:**

- **One deterministic scalar, recomputed by the verifier** from the delivered file, in seconds, on
  two cores: no clock, no network, no model at scoring time.
- **Instances you control**: they exist, or a fixed-seed generator you ship produces them, and
  there are enough of them for the batch you promised.
- **No answer we could reuse as the bar**: a published optimum, a leaderboard value, or - on a
  defect task - the patch itself on an agent-visible path. If the number can be looked up instead
  of computed, the task measures lookup.
- **A licence that allows the use**, recorded as a string in `provenance.json`; when it is unclear,
  ship a generator and no upstream bytes.
- **`c` cannot clear the bar.** Write the competent heuristic from the statement and measure it; if
  it passes, the shape is dead before packaging starts.

**Audit the claim.** Summaries lie in a predictable direction: a source quotes the metric its
authors optimised, for the inputs they cared about. Every lane has lost a task to a summary taken at
face value:

- **Does the grounding claim hold?** A best-known value quoted for a different objective; a "no
  proven optimum" taken from a 2019 paper; a fix PR closed unmerged. Read the primary artefact.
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

A package is five documents that must tell the same story: what the agent is told, what the
environment exposes, what the grader recomputes, what the truth contains, and what the provenance
asserts. Every defect in this lane's history is one of those five disagreeing with another, so the
build step exists to make agreement mechanical: `--check` runs the alternative against every hidden
instance, runs the four gates, removes `__pycache__`, deletes raw instances the task never uses, and
renders the README table from `gate.json`.

Two conventions reviewers check mechanically: `solution/solve.sh` copies the oracle from
`/solution/plan.py` (the solution tree is mounted at `/solution`, not `/app/solution`), and
`[metadata]` carries `author_name`, `author_email`, `author_organization`, `author_profile`,
`relevant_experience` and `conflicts_of_interest` on top of `expert_time_estimate_hours`.

**The domain surface is deliberately small.** A new benchmark means cloning the closest working
package and replacing only `model.py`, the starter `plan.py`, `solution/plan.py`, `bench.py`,
`grade.py`, the instance JSON/truth/gate and the raw data - the skeleton, Dockerfiles and role
wiring do not change. `tools/tb200b/build_spider.py` and `tools/tb200b/build_ortec.py` are the two
worked examples; if a new source seems to need a new skeleton, the source is unusual, not the
package.

## Starter isolation

**Separation must be structural, not textual.** The shipped file defines what the agent can do, and
a deleted comment removes a hint without removing a capability. A local review rejected a package
with one sentence: *"change `solve()` to call `_balance` and it passes everything."* The generator
had cut the reference at `def solve(`, which kept the balancing stage inside the file shipped to the
agent - the comment was gone, the function was not.

The rule is therefore about the cut point, not the prose:

1. Cut the reference at **`def _length(`** - neither `_balance` nor `_drain` may reach the image.
2. Replace the module docstring with a neutral one. The original said "Reference answer … Stage 2",
   which is a hint.
3. Ship only the total-distance `solve()`, and say in the instruction that it optimises the total
   distance, not the scored objective.

`alternative.py` is regenerated from the same head every build. Never hand-edit it and skip the
calibration: one package claimed 1882/2906/4907 in its README while the files produced
2342/2984/5247.

## Grader and isolation

**Check the whole result contract before scoring.** Require exactly the expected nonempty set of instance IDs, one result per ID, valid dimensions and finite values. Reject empty, partial, duplicate or extra results; do not let `zip` silently shorten the test set. Recompute objectives in the parent from its own data, and exercise these malformed submissions through the shipped grader.

**Hidden state stays outside the submission process.** An objective bound method, closure, imported generator or readable descriptor can expose its parameters even when `truth.json` is protected. For hidden-oracle tasks use a parent/service-owned query protocol; enforce budget, domain and wall timeout there. Public optimisation inputs may be sent to the child, hidden parameters and scoring anchors may not. Verify filesystem/process isolation under the production identity; a same-user Windows replay proves protocol behavior only.

Treat the submission as hostile code that runs on the same machine as the scorer. Four invariants,
and every one of them has been violated once:

1. **Recompute, never read.** `solve()` receives exactly five keys: `id`, `points`, `demands`,
   `capacity`, `max_routes`. Public instances additionally carry `gate` and `reference` for
   `bench.py`; graded ones do not, and the instruction must say so. Read `truth.json` into memory,
   then protect it from the child without deleting it; the parent recomputes every route length and the maximum, and never trusts a
   number the submission reports.
2. **Score from a different privilege domain.** Run the submission in a child that drops to uid
   65534 (`setgroups([])`, `setgid`, `setuid`); if the drop fails, fail closed. `chmod 700` the
   reward directory **before** the child starts - otherwise a submitted `plan.py` can write
   `/logs/verifier/reward.txt` during import. Send child stderr to a temporary **file**, never a
   pipe (a daemon can hold the pipe open).
3. **Fail closed, and tear down the whole tree.** Kill the process group on **every** exit path, not
   just on timeout: a forked grandchild that survives a successful run can write a marker after the
   verifier exits.
4. **Emit the envelope the platform reads**, including on failure: `reward.txt`, `objective.json`
   (`{"direction": "min", "aggregate": ..., "instances": [...]}`) and `ctrf.json` with the summary
   **under `results.summary`** (`{"results": {"tool": ..., "summary": {...}, "tests": [...]}}`). A
   top-level `summary` is rejected, and a failing run that emits no CTRF is reported as a verifier
   crash rather than a zero score.

Determinism is part of the contract: integer distances, no clock, no randomness, one process for all
hidden instances, 600 s total.

## Control roles

The controls are the falsification apparatus: four points on the instrument that must land where the
design says they land. A package whose controls pass by accident is untested, not verified.

| Role | What it must be | Expected reward |
|---|---|---|
| `reference` | `solution/plan.py` | 1 |
| `alternative` | independently implemented method with a different search/construction principle | 1, ≤ bar on every hidden instance |
| `naive` | laziest legal plan (nearest neighbour / first fit) | 0, measurably worse and failing the declared pass rule |
| `empty` | submit nothing | 0 |

The alternative is the independent witness that the bar is reachable. It must differ in algorithmic principle; changing only the acceptance rule of the same search is not sufficient independence. It sometimes
beats the reference (a real case: 1,408 vs 1,432), which is fine and is the strongest evidence you
have that the bar is not tuned to one implementation.

## Gate and calibration

**Freeze the evaluation design before measuring it.** For a generated hidden family, save the generator version, sampling rule and holdout manifest before running solvers. Report every sampled instance, including failures; never retain only seeds where the reference and alternative pass. Repeated runs on the same fixtures test repeatability, not generalisation. Compare stock solvers, short local search or restarts, and cheap model fitting at the same declared budget. A weak named baseline is not evidence that all cheap methods fail.

```
gate = floor(reference + 0.40 * (baseline - reference))    per instance, minimise
```

`baseline` is a named public solver measured on the same instance under the same budget; `start` is
no longer the anchor, it is only the plan the agent is handed. Packages booked before the anchor
moved keep their numbers (see the bookkeeping paragraph at the end of this section).

**A bar is a demand on the demonstrated headroom, and its tightness is bounded at both ends.**
`reference` is what we proved can be done, `start` is where the agent begins, and the bar may sit
anywhere in `[reference, baseline]`. Two solvers pin that interval from opposite sides:

- **From below, by your weakest legitimate witness.** Every alternative you accept must clear the
  bar, so the bar must sit at or above the worst of them. A first-improvement drain lands within a
  few percent of the reference on this lane, either side, which is why 40% of the band is
  comfortable slack and 5% would not be.
- **From above, by the strongest public solver you can name.** `gate < baseline` is the constraint
  that makes `difficult` defensible: anyone can install OR-Tools or SciPy, run it on the same
  instance under the same budget, and see it fail. A bar above the public solver is not strict, it
  is unreproducible - the only thing standing between the agent and a pass is our own claim about a
  starter we deliberately weakened.

The shape is live exactly while the lower bound is under the upper bound. If `baseline` sits at or
below `reference`, the two bounds cross and no placement works: our reference cannot beat the stock
solver, so the task has no specialist headroom. Change the instance family or the objective; a
stronger algorithm is the wrong repair.

So alpha is a policy number set by the weakest legitimate alternative, not by taste: 0.40 here,
0.3-0.5 the whole defensible range. With the baseline as the anchor, `gate = floor(reference + 0.40 *
(baseline - reference))` puts the bar 40% of the way up from the reference, so the agent must close
60% of the band. That is the canonical direction for new packages; the older anchor substitutes
`start` for `baseline` and demands only 40%, which is why it was retired (ten packages keep it, see
below).

This is checkable rather than trusted: render the formula from the same constant that computes the
gates, and `python tools/tb200b/gate_audit.py --check` recomputes the directions from
`instances[].gate`, `start`, `baseline` and `reference`, exiting non-zero when an instance matches
none.

- `start` - the longest route produced by **the file you ship** as `environment/app/plan.py`.
- `baseline` - one named public solver, version, budget and its value per instance, recorded in
  `authoring/evidence/baseline.json` with the command that reproduces it.
- `reference` - `solution/plan.py`: same construction, plus a bottleneck-aware balance search.
- Hard constraints: `gate ≥ reference` (the reference passes its own bar), `gate < baseline` (the
  stock solver fails it), `naive` failing the declared pass rule, and `alternative` at or below
  `gate` on **every hidden instance**. `build` refuses a package whose alternative misses any hidden
  gate, and a package whose band is under 2% on any hidden instance is not worth submitting.
- Every published number (README table, instruction range, `max_routes`) is rendered from
  `authoring/evidence/gate.json`; never retype it.

**A published bar is a historical fact.** Bars move in two steps, and each step leaves the old
packages alone:

| `bar_anchor` in `gate.json` | arithmetic | demand | packages |
|---|---|---|---|
| `starter` (called `trivial_anchored` in older files) | `start + 0.40*(reference - start)` | 40% of the band | D-03 to D-14 |
| `reference` | `reference + 0.40*(start - reference)` | 60% of the band | D-15 onwards |
| `baseline` | `reference + 0.40*(baseline - reference)` | 60% of the measured band | new packages, once `baseline.json` exists |

Do not rebuild an old task just to move it onto a newer anchor: a rebuild costs the slot's evidence,
re-runs the controls against a different bar, and can turn a passing alternative into a failing one.
Rebuild only when that task has its own fix to make. `python tools/tb200b/gate_audit.py` recomputes
which anchor a package used from the numbers; the full list is in `references/evidence.md`.

## Instruction and docs

The instruction is part of the measuring instrument. It must be **sufficient to be solvable and
insufficient to be shortcut**: complete about the contract, silent about the method.

Write: the problem, the five-key schema, legality (capacity per route, every customer exactly once,
at most `max_routes` routes), the objective (rounded Euclidean length of the longest route; total
distance not scored), a self-contained deliverable using only the standard library, the 28,800 s
budget and no network, the bar formula, "all hidden instances at or below the bar", and that
grading is deterministic.

- Do **not** write how many instances exist ("the three public instances" once disagreed with the
  two actually shipped) and do not name the reference algorithm. Any factual claim in prose has to
  be rendered from the artefact that decides it, or it will drift.
- README needs `## Difficulty` (real or synthetic data, and who does this in the real world),
  `## Reference solution`, `## Verification`; every number comes from `gate.json`.
- `task.toml`: `schema_version="1.4"`, `artifacts=[{source="/app/plan.py"}]`, `[agent] user="root"`,
  `timeout_sec=28800.0`, `[metadata] expert_time_estimate_hours`, and both `[environment]` and
  `[verifier.environment]` with `cpus=2, memory_mb=4096, storage_mb=4096, gpus=0,
  network_mode="no-network"`.

## Local gates

Local gates are a **cost-ordered funnel**: cheap checks that can only produce false alarms, never
false passes, in front of the expensive authoritative one. If a local gate can pass while the review
fails on the same criterion, it is not a gate and should be deleted.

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

Use the authoritative oracle in a tight loop, and treat it as an oracle rather than a scoreboard:
its job is to find the class of failure, not to certify the package.

```powershell
python tools/tb200b/local_review.py <pkg> --slot D-<NN> --timeout 45 --json <out>.json
```

It runs `format,oracle-nop,rubrics` on `36.103.236.101` and answers in minutes; the cloud rubrics
queue is 2-5 hours. Classify a failure before acting on it: the first two bullets below are
mechanics, the last two are service failures rather than package defects.

- `--slot` must differ from the package directory name.
- The wrapper's poller returns `state=unknown`; read the real result with
  `cf local results <run> --output json` over the same SSH channel.
- If the review returns `state=done`, `error=1` and `NonZeroAgentExitCodeError`, the **reviewer's
  own shell** rejected a command (for example `rm -rf`). That is a service failure, not a package
  defect: rerun under a new slot.
- If `ngrams` reports `reference corpus unavailable: .../cflocal/corpus`, the review host is
  missing its corpus. `format` and `rubrics` still ran; note it and treat the review as green when
  the rubric failures are empty.

A green local review is the counted receipt (lead decision 2026-12-09): `format`, `oracle-nop` and
`rubrics` all pass, P0=0 and P1≤2. Submitting to the platform is optional; do it only when you want
a second opinion, and then from the lane root:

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

**Evidence must bind bytes.** A run id proves that a grader ran; it does not prove it ran on the
package you are counting, and the two have diverged twice on this lane. So every receipt is stored
with the run that graded a specific build, and a re-submission keeps the old run rather than
overwriting it.

```powershell
python tools/tb200b/pipe_d.py receipts     # poll in-flight runs; passing ones become entries
python tools/tb200b/pipe_d.py status       # gates / platform run / counted per package
```

Counting rule: `format`, `oracle-nop` and `ngrams` passed, `rubrics` has **P0=0 and P1≤2**
(`scope` ignored), and the review ran on the bytes in `stages/d/<task>`. A local review counts when
the host can run that set; that host has no ngrams corpus, so `ngrams` errors there instead of
passing, and the entry carries `evidence_missing: ngrams`. P0 is the nine hard criteria
(`scientifically_grounded`, `essential_difficulty`, `well_specified`, `solvable`, `verifiable`,
`anti_cheat_robustness`, `deterministic_reproducible`, `task_security`, `solution_quality`);
`difficult`, `novel` and `agentic` count as P1.

`handoff/algo/ledger-d.json` holds one entry per counted task (slot, task, run, p0, p1, note).
`in_flight[].platform_runs` is a list: when a slot is resubmitted, keep the old run with a note
about which bytes it graded, so "fixed and resubmitted" stays auditable.

## Batch loop

`tools/tb200b/pipe_d.py` is the whole loop; do not hand-roll it. The loop is **artifact-gated**: a
stage counts only when its artifact exists, never when its exit code is zero - a builder that
quietly rejects a package still exits 0, and a batch that trusts exit codes reports success while
writing nothing.

```powershell
$env:TB200_LEDGER='handoff/algo/ledger-d.json'
python tools/tb200b/pipe_d.py pool --ids 341-360          # download, then measure start/ref/gate/gap
python tools/tb200b/pipe_d.py plan --tier 3000            # inspect unused development candidates; do not select holdout by margin
python tools/tb200b/pipe_d.py build --name <task> --tier 3000 --customers "2,900-3,100" `
    --public <sid,sid,sid> --hidden <sid,sid,sid> --check
python tools/tb200b/pipe_d.py submit handoff/algo/stages/d/<task> --label algo-d-b<N> --slot D-<NN>
python tools/tb200b/pipe_d.py receipts                    # poll runs in flight, record the passes
python tools/tb200b/pipe_d.py status                      # four gates / platform run / counted or not
```

- `plan` excludes previously used IDs but its legacy margin ranking is a development aid only. Do not use its three widest margins as generalisation evidence. Freeze a source-supported split independently of measured solver outcomes, then report every instance.
- `build` measures the alternative against all hidden instances and **refuses to emit a package if
  any one of them misses the bar**.
- Only the lane root calls the submitter. One label per batch, one slot per task.

## Receipt failures

A failure has a **layer**, and the layer decides whether it is worth a slot. Shape failures are
properties of the problem class and survive every edit; contract failures are repairable; service
failures are not yours at all.

| Failed item | Look at first | Fixable? |
|---|---|---|
| `difficult` / `novel` / `agentic` | Which method the reviewer says clears the bar | No - shape level. Keep as a P1 remnant, do not resubmit |
| `well_specified` | Instruction numbers vs truth, key counts, instance counts, `max_routes` provenance | Yes |
| `essential_difficulty` | Whether the task is "one pass and done" | Usually travels with the three above |
| `anti_cheat_robustness` / `verifier_execution_isolation` | uid drop, chmod 700, stderr to file, whether hidden state is inaccessible | Yes, in the grader |
| `deterministic_reproducible` | Any clock, RNG or float accumulation | Yes - fix seeds, use integer distances |
| `solvable` / oracle not 1 | Re-run the shipped bytes locally first | Yes, usually resources or contract |
| `task_security` | Truth, labels or keys inside the image | Yes |
| Only `format` / `oracle-nop` fail | Archive layout, task name, timeouts | Yes |

Queueing 2-5 hours per review is normal. **If the only remaining failure is `difficult`, do not
resubmit** - a second run will not change a shape verdict and costs a slot.

## Scale and ceilings

**A ceiling is set by the cheapest method that clears the bar.** Everything else is packaging. That
single sentence explains the whole table below, and it is the number to estimate before committing
to a source: if a competent method clears the bar, the task is dead no matter how much the numbers
are tuned.

- Building one task takes 5-50 minutes on a shared machine: 1,400-3,600 customers about 5-15
  minutes, 5,000+ about 25-50. CPU contention can double or quintuple the wall clock.
- The grading environment is 2 cpu / 4096 MB. The reference must finish six instances in a few
  hundred seconds; at ~9,000 customers a Python distance matrix is already near the memory limit,
  so **stay under 4,500 customers** unless there is no alternative.
- `timeout_sec = 28800`; whatever the instruction promises must match the toml.
  `expert_time_estimate_hours` is mandatory. `--k8s` only holds when cpus <= 2 and mem <= 4096.
- **Known ceilings, do not retry:** a total-distance objective or a minimum dominating set is
  cleared by the textbook solution, so `novel` and `difficult` both fail; alpha cannot rescue a
  shape whose competent method already sits at or below the reference, because the bar is then
  already as high as it can go; writing a stronger reference per task works but turns an hour into a
  day, so at batch scale treat `difficult` as an accepted P1 remnant.
- **A third objective on the same instance set does not work with this engine.** The service-level
  variant (minimise total distance under a cap on the longest route) fails because balancing the
  starter inflates the total more than the sum search recovers, so the "reference" ends up worse
  than the trivial anchor and the alternative beats it. Two tasks per set is the practical limit -
  which is the same supply law as `Suite mining`, seen from the ceiling side.
- **The data's nature decides `scientifically_grounded`.** Synthetic instances were accepted as a
  benchmark, but the review called the work generic heuristic routing; the same shape on real
  operator data passed that criterion. Prefer real published data.
- **A one-file heuristic cannot escape the genre trio.** `novel` + `difficult` + `agentic` arrive
  together because the deliverable is one `plan.py` edit with no environment loop, which is P1=3 and
  over the counting rule. Only a multi-step deliverable (iterative submit/observe, or a rule that
  must be discovered from feedback) changes that; it is a new design, not a packaging fix.

### Widening the band

The band `b - r` is the difficulty; the bar is only a cursor inside it. Four levers move the band
itself, cheapest first:

| lever | what it does to the band | cost |
|---|---|---|
| **instance structure** | choose families where the stock solver is weak: few long routes, tight capacity, clustered demand, heterogeneous fleet. On this lane the fleet count alone moves the band from 1% (75+ routes) to 30% (19 routes) | free - it is a selection criterion |
| **objective** | score a scalar the stock solver does not optimise (bottleneck, worst-case, cap-constrained sum), so its search direction is wrong | free, but only 2-3 objectives per family survive |
| **budget** | shorten the solver's time limit: a heuristic that needs long search loses more than a structured method | cheap, but it also handicaps the reference |
| **constraints** | add a rule the stock solver would silently break (fleet cap, coupling, precedence) | expensive - it can make the task unsolvable, and it must be visible to the agent |

The first two are the ones that worked here. The last one is what turns a routing exercise into a
different problem, and it is also the fastest way to produce a package nobody can pass.

### What this lane cannot promise


1. **`difficult`.** A competent one-shot heuristic captures most of the band on many instances, and
   the only thing holding the bar down was our own weakest alternative. Anchoring on a measured
   baseline makes this checkable instead of guessed - and on the first package probed, two of four
   bars sat in the wrong place. Expect to spend the time on measuring, not on writing a stronger
   reference.
2. **`novel` / `agentic`.** After a dozen tasks of the same family, a reviewer may call it the same
   problem again. The only real fix is changing the objective or the benchmark.
3. **Reviewer variance.** The verdict tracks the shape, so the same shape scores P1=0 or P1=1 run
   to run. Plan a portfolio, not a perfect task.
4. **Throughput.** Instance supply is the ceiling; see `references/instances.md` for the inventory.
   XL is nearly used up - after the engine fix, twelve re-pooled leftovers sat at 0.3-1.5% margin,
   so only a few more tasks are worth building. X (n≤1,001) can carry a few more, but a textbook
   solver gets closer on small instances.

## Pitfalls

Every row below is a defect in one of six layers: **measurement** (the numbers are wrong),
**information** (the answer or a hint is reachable), **isolation** (the submission can affect the
score), **arithmetic** (published numbers disagree with each other), **evidence** (a claim outlives
the bytes it describes) and **grounding** (the data does not carry the scientific claim). Naming the
layer is what makes the fix general: the same defect reappears in a different file.

| Symptom | Cause (layer) | Fix |
|---|---|---|
| "change `solve()` to call `_balance` and it passes" | information: the shipped file still contains the winning stage | cut at `def _length(`, neutral docstring |
| README and gate numbers disagree with the files | measurement: the alternative was edited without recalibration | regenerate roles, measure the shipped bytes |
| reward flipped from 0 to 1, ctrf replaced | isolation: the child ran as root | uid 65534, chmod 700, stderr to a file |
| `well_specified` fails | arithmetic: `bench.py` passes 7 keys, `grade.py` passes 5 | both pass the same five keys |
| `well_specified` / `instruction_clarity` fail | arithmetic: the instruction states an instance count | never state counts |
| a method is judged infeasible and the run dies | measurement: the fleet cap was taken from the starter alone | `max_routes = max(start, ref, alt, naive route counts)` |
| 7,000-customer build eats 3 GB and thrashes | measurement: full savings list and full insertion scan | neighbour-pair savings, `heapq.nsmallest`, hybrid scan |
| `IndexError`, or a customer disappears | measurement: `pos`/`route_of` out of sync after a move | `sync()` the touched routes; no cross-route swaps |
| the bar equals start | measurement: degenerate instance | exclude `gap_pct = 0`, `build` refuses it |
| a stock public solver passes the bar | measurement: the bar was placed above the baseline without measuring it | record `baseline.json`, enforce `gate < baseline`, and re-place the bar inside the band |
| the band is under 2% and the package flips between passes | measurement: the instance was never band-checked; many-routes instances pin the longest route near `max(2*d(0,i))` | prefer small fleets, or reject the instance; do not tune alpha |
| a receipt grades old bytes | evidence: the run was queued before the fix | record the bytes; resubmit and keep the old run |
| local review says `state=unknown` | evidence: the wrapper poller is broken | `cf local results <run> --output json` |
| console raises `UnicodeEncodeError: gbk` | measurement: Chinese rubric text printed to a gbk console | set `PYTHONIOENCODING=utf-8`, or write to a file |
| `ngrams` fails | information: upstream scaffolding copied verbatim | copy the interface contract, write the prose yourself; keep overlap under 0.10 |
| reviewer rejects "two orders of magnitude" / calls the comparator not independent | arithmetic: the README overclaims and hides the alternative's numbers | render the alternative's measured value per held-out instance; say "same construction, different acceptance rule", never "independent" |
| a synthetic benchmark draws P0 `scientifically_grounded` | grounding: generated instances read as background, not as a scientific setting | prefer real published data. If the source is synthetic, state it plainly and expect this P0 |
| a one-file heuristic draws `novel` + `difficult` + `agentic` (P1=3) | information: the genre gives one edit and no feedback loop | only a multi-step shape escapes it; packaging cannot |
| the shipped starter needs 7.75 GB on the largest public instance | measurement: all-pairs Clarke-Wright savings | above 4,000 customers the starter uses the neighbour-pair variant, exactly like the reference; keep public instances below ~6,000 |
| reviewer contradicts "every instance is 94-100% loaded" | arithmetic: the claim was hand-written | compute utilisation from the raw demands and render the real range; state real vs synthetic |
| the README formula produces gates different from the stored truth | arithmetic: the formula text was edited by hand while the arithmetic lives elsewhere | render the formula from the builder constant; regenerate the app README and `bench.py` whenever a constraint is added |
| a constraint is added to the instruction but `bench.py` ignores it | arithmetic: environment docs drifted from the grader | any constraint the grader checks must be visible in `bench.py` and the app README |
| `solvable` fails with a missing-file error on the oracle run | isolation: `solve.sh` copies `/app/solution/plan.py`, but the oracle tree is mounted at `/solution` | `cp /solution/plan.py /app/plan.py` |
| `ctrf_reporting` fails | arithmetic: the summary is at the top level, or the failure path emits none | put `summary` under `results`, and write a zero-reward CTRF on failure |
| `task_toml_schema` fails on metadata | arithmetic: `[metadata]` lacks author fields | add `author_name`, `author_email`, `author_organization`, `author_profile`, `relevant_experience`, `conflicts_of_interest` |
| `solution_explanation_quality` / `task_readme` fail | arithmetic: the README describes an insertion rule the code does not implement | describe the code you ship, not the textbook version of it |

## Checklist

Two invariants run through the list: **the batch advances on artifacts, not exit codes**, and **every
published number is rendered, never typed**. Each line is falsifiable - a command or a file to open -
and a checklist item that cannot fail is not a check.

Six mechanical checks, not four (see `handoff/algo/prompts/COMMON.md`, Mill): the reference runs twice
and must agree with itself, the no-op/empty submission fails, **every trap fails**, every alternative
passes, the naive route fails the declared pass rule, and the `gate.json` formula matches
`instances[].gate`. If a natural baseline clears the bar, discard the task - do not raise alpha.

Run this top to bottom; each line has a command or a file to open.

- [ ] The suite passes the six tests in `Suite mining`; the instances you plan to use are absent from
      every package's `provenance.json`.
- [ ] The competent heuristic `c` was written from the instruction and measured **above** the bar.
- [ ] The evaluation split is frozen independently of solver outcomes; no largest-margin selection for hidden tests.
- [ ] `build --check` exits 0 (it refuses if the alternative misses any hidden gate).
- [ ] `environment/app/plan.py` contains no `_balance`/`_drain` and has a neutral docstring.
- [ ] `gate.json`, the README table and the instruction's ranges agree (all rendered, not typed).
- [ ] `tests/grade.py`: public-schema keys only, truth protected without deletion, uid 65534, chmod 700, stderr to a file,
      killpg on every exit path, CTRF summary under `results`.
- [ ] four gates green: `verify.ps1 <task>` exits 0.
- [ ] local review shows no failing checks, or only `difficult` / `novel` / `agentic`.
- [ ] submitted under a never-used label; `tasks[0].task_id` carries today's folder.
- [ ] `receipts` run; the entry (or the repair note) is in `ledger-d.json`.
- [ ] Sealed right after the receipt: `python tools/tb200b/archive_lane.py seal <pkg> --run <run-id>
      --p0 <n> --p1 <n>`, then `check` reports no drift. A repair needs a new run id and a new seal;
      `build` only bundles ready/reviewed packages.

## References

- Current shared author contract (bundled): [author-contract.md](references/author-contract.md). Read this before using historical template examples.

- Pipeline and baked-in rules: `handoff/algo/PIPELINE-D.md`
- Instance inventory and sid map: `references/instances.md`
- Receipt evidence, dead shapes and engine drift: `references/evidence.md`
- Sibling skills: `skills/cf-ideation-record/SKILL.md` (lane C), `skills/cf-ideation-issue/SKILL.md`
  (lane E)
