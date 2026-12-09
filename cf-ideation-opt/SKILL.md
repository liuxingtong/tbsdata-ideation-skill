---
name: cf-ideation-opt
description: Use when authoring a TB200/CosmosForge optimisation task for lane B (a paper-defined variant), from finding the paper or benchmark behind a problem to a package that passes the four local gates, and for reading the platform verdict afterwards. Covers source hunting (including MCM/ICM themes and the papers behind them), the shape test, the gate arithmetic, the verifier isolation harness, the four control roles, the four local gates, the submit/receipt/ledger loop, and the known failure modes. It does not choose the science or the genre.
---

# Lane B: authoring a paper-defined optimisation task

## Map

You are building a CosmosForge task in which the agent reads a problem defined by a paper or a
benchmark, delivers one `.py` file, and is scored on a deterministic scalar objective against a
gate computed from our own reference and a trivial anchor.

**Use this** when the model is defined by a paper or a benchmark rather than by a textbook, when we
can generate the instances ourselves, and when the objective is one number the verifier recomputes.

**Do not use it** when the problem is a textbook model as-is (TSP, knapsack, graph colouring, plain
MAPF/join/FJSP), when the instances are a public contest set, or when a straightforward heuristic
written from the statement clears the gate.

The sections are the work order, top to bottom. `Batch loop` and `Receipt failures` take over once
you run several tasks at a time; `Pitfalls` and `Checklist` are the last read before a slot is
spent.

## What fails

The genre criteria (`novel`, `difficult`, `scientifically_grounded`) judge the
problem class, not the packaging. Lane B evidence:

| shape | platform verdict | status |
|---|---|---|
| MAPF dense formation (den312d, B-01) | all four checks pass | live (1) |
| same MAPF, different map (maze/random32/random64/warehouse) | `novel`, `difficult`; "a no-search greedy dispatch clears all gates" | dead (4) |
| join ordering (JOB-derived, our cost model) | `novel` + `scientifically_grounded` | dead |
| flexible job-shop + setups, old gate (0.4 of the gap) | `difficult`/`novel`/`scientifically_grounded`; "no-search greedy clears all eight hidden gates" | dead |
| same job-shop, gate tightened to `1.10 * reference` (b13) | still `difficult`/`scientifically_grounded`/`novel`; "small synthetic, an undergraduate could do it in days" | dead (gate tightness is not a genre fix) |

The test: **read the statement, write a "normally good" heuristic, and see if it
clears the gate.** If it does, the shape is dead. Two levers, both needed:

1. **Gate tightness.** `reference + 0.4*(trivial - reference)` is only as tight as the trivial
   anchor allows: when the trivial plan is far worse than the reference, 40 % of that gap is a wide
   door and a no-search greedy walks through it. The B-lane answer on 2026-12-09 was
   `gate = 1.10 * reference` (within 10 % of the reference). It removed the
   "greedy clears the gate" finding, but the tasks still failed as standard
   synthetic problems. Tightening is necessary, not sufficient.
2. **Problem class.** The model must not be a textbook one. Either the coupling is
   specific to the scenario, or the solver has to *discover* the model from the
   data before optimising. Renaming or reskinning a standard model does not help.

Before building, write one sentence in `provenance.json` under `why_not_textbook`:
why a normally good heuristic cannot clear this gate. If you cannot write it, stop.

**Measured 2026-12-09: a reference can equal a one-line heuristic and still pass.**
On the eight hidden instances of the accepted MAPF dense-formation task, the
"plan the agent whose own goal is nearest first" ordering gives exactly the
reference cost (8/8 instances, mean gap 0.0%) while the input-order baseline is
2.4x worse. The task passed because the reviewer did not try that ordering, not
because the reference was strong. So the naive-vs-reference ratio proves nothing
on its own: record the cost of the strongest one-line heuristic in
`authoring/evidence/gate.json` as `strongest_heuristic` and require
`strongest_heuristic > gate`. If it does not clear that bar, the reference is too
weak and the family will be caught eventually.

**Second rule (measured 2026-12-09): an independent implementation must also pass.**
On the random-goal dense instances the reference solved every hidden case, while an
independently written alternative failed two of ten in both rounds: the feasible space
was thin enough that only the reference's priority order worked. Reviewers read that
as "the author knows the answer", which is worse than a loose gate. So require a
second, differently structured solver to solve **every** hidden instance and clear the
gate. If it cannot, the instances are brittle and the family is disqualified - do not
fix it by loosening the gate.

## Paper mining

The source decides whether `novel` and `scientifically_grounded` can pass at all, so this is the
section worth an hour. A source is a **paper that defines a structured problem in order to measure
algorithms**, not a paper that happens to use a standard one. Three places that pay:

1. **A paper or benchmark that defines the model.** The paper states the decision, the objective,
   the constraints and the instance distribution; the benchmark publishes instances or a generator.
   Examples: movingai for MAPF, JOB for join ordering, PSPLIB for RCPSP, OR-Library for scheduling
   and packing, TSPLIB/CVRPLIB for routing.
2. **A modelling-competition theme plus the papers behind it.** MCM/ICM problems
   (mathmodels.org, COMAP) are scenarios, not models: take the theme, then find one to three
   operations-research papers that formalise it. Examples:
   - MCM 2016 Problem D (airport security) -> checkpoint queueing and staffing (discrete-event
     simulation plus a staffing MILP);
   - MCM 2017 Problem C (truck platooning) -> platoon routing and coordination (multicommodity
     network flow);
   - MCM 2022 Problem E (forest carbon) -> land-use allocation under a carbon objective.
   Use the papers for the model and the instance distribution; never copy the MCM statement, data
   or figures.
3. **A new instance library whose paper documents the generator** and the best-known values.

The test is one line each: **which paper, which instance distribution, which baseline.** If any of
the three is missing it is not a source yet; if the paper only *uses* a textbook problem it is lane
D's material at best, and a reskin of a standard model is dead on arrival however good the data.

**Search routes that work from this workstation:** Google Scholar / Semantic Scholar / arXiv for
the model name plus "benchmark" or "instances"; the benchmark sites themselves (movingai,
OR-Library, PSPLIB, JOB repository, CVRPLIB); the reference list of a recent survey. Prefer a paper
that reports the instance generator or a public instance set over one that only reports results.

**Record every candidate** in `authoring/provenance/sources-b.md`: URL, version, licence, why
accepted or rejected. Applying the admission test in `Source audit` to a candidate takes an hour;
skipping it costs a review slot and a week.

**Shape test, before building.** Write the "normally good" heuristic from the paper's model and
measure it against the gate. If it clears the gate, the source is not hard enough - `What fails`
has the measured case, and the `strongest_heuristic` field it asks you to record.

**Rule 0 (the one that explains every failure so far): the reference must be the
paper's algorithm, not a textbook baseline.** Prioritised planning, EDD, hill climbing
and list scheduling are the *baselines* a paper compares against; reproducing them as
the reference guarantees that the "hard part" collapses to one heuristic step (measured:
a nearest-goal ordering ties the B-01 reference; coordinate descent clears the staffing
gate; EDD beats everything on the deadline instances). Reproduce the paper's own method
(CBS/PIBT, LNS, Lagrangian, SOTA metaheuristic) and calibrate the gate against it: the
paper's contribution is exactly "strictly better than the greedy baseline", so a
one-line heuristic cannot pass and the difficulty story becomes "match the state of the
art", which is both true and defensible.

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

Clone `handoff/algo/stages/b/accepted/mapf-dense-formation/` and change only the
instance generator, the solvers/roles, and the docs:

```
<task>/
  task.toml  instruction.md  README.md
  environment/{Dockerfile,.dockerignore,app/{instances.json,<entry>.py,bench.py,README.md}}
  tests/{Dockerfile,test.sh,grade.py,truth.json}
  solution/{<entry>.py,solve.sh}
  authoring/provenance/{build_instances.py,sources-b.md,provenance.json}
  authoring/evidence/{gate.json,controls.json,roles/{naive.py,alternative.py}}
```

Keep the grader skeleton, Dockerfiles, `.dockerignore` and `bench.py` structure
unchanged; only the domain logic changes. Fewer edits means the four gates stay
reproducible.

**One edit you must make:** the template's `authoring/provenance/build_instances.py` still writes the
pre-2026-12-09 bar (`trivial + alpha * (reference - trivial)`). Change that line to
`reference + alpha * (trivial - reference)`, or the package ships the loose direction while its skill
claims the strict one. `gate.json` must then carry `formula_direction: "reference_anchored"`.

## Starter isolation

Whatever ships in `environment/` is an answer key unless you check it. Three leaks that have already
cost review slots:

- the reference implementation itself, or a comment that describes it;
- a helper that encodes the scoring (a benchmark script that calls the *solution* rather than the
  *objective* is a leak; calling the objective is the point);
- the fixture with the answer filled in, or a log from a passing run.

The rule: the agent-visible tree must be enough to **attempt** the task and not enough to **shortcut**
it. `visibility_check.py` catches the blunt cases; grep for the upstream patch text for the rest.

## Grader and isolation

- Read `truth.json` into memory, then `os.chmod(TRUTH, 0o000)`. Do not `unlink`:
  a second verifier run must still work.
- Run the submission in a child process with
  `Popen(..., user=65534, group=65534, extra_groups=[], start_new_session=True)`.
  Copy the submission into the child's own `scratch/` (777); keep
  `/logs/verifier` root-only (700); send `stderr` to a file, never a pipe; kill
  the process group on timeout.
- The parent validates the answer and recomputes the objective itself; never read
  a number reported by the submission. CTRF `start/stop` is a constant (no clock).
- This `Popen(user=...)` harness is the one that made `anti_cheat_robustness` and
  `verifier_execution_isolation` pass after the warehouse repair. A `preexec_fn`
  version was rejected as "not a robust child harness".

## Control roles

| role | what it is | requirement |
|---|---|---|
| `reference` | `solution/<entry>.py` | reward 1 |
| `alternative` | an independent algorithm family, not a constant tweak | reward 1, every hidden instance <= gate |
| `naive` | the laziest legal shortcut (input order, nearest neighbour, first fit) | reward 0, at least 25% worse than the reference |
| `empty` | no submission | reward 0 |

An alternative that beats the reference is fine; it is independent evidence.

## Gate and calibration
Write the same formula in `instruction.md`, `README.md` and `gate.json`:

```
lane default   gate = reference + alpha * (trivial - reference)   alpha in (0.3, 0.5), default 0.4
tightened      gate = 1.10 * reference                         (B lane, 2026-12-09; family stopped)
```

The first line is `COMMON.md`'s form and, since 2026-12-09 evening, the only one for new builds: the
bar sits `alpha` of the gap **above the reference**, so a wider trivial-reference gap buys only
`alpha` of extra room. Packages built before that switch wrote
`trivial + alpha * (reference - trivial)` instead, which lands lower on the same gap and is
therefore looser; their `gate.json` keeps those numbers and carries
`formula_direction: trivial_anchored`. Do not mix the two inside one batch.

Calibrate through the real `tests/grade.py`, always with three extra probes:

1. `naive` must be reward 0 and `|naive - reference| / reference >= 0.25`;
2. `alternative` must be reward 1 on every hidden instance;
3. write a **no-search greedy** and a **short hill climb** yourself (do not ship
   them) and run them through the grader. If either clears the gate, tighten the
   gate or change the instances before submitting.

For a minimisation problem `gate >= reference` (the reference itself must pass).
Build `gate.json` from the shipped bytes and render every README number from it;
never hand-copy numbers.

## Instruction and docs

- `instruction.md`: objective (including rounding), input schema, delivery
  signature, budget (28800 s to solve, 600 s to grade, 2 cores, no network,
  standard library), the gate formula, all-instances-or-zero, determinism.
  Every rule must match the grader word for word: a "waiting is free" sentence
  against a `len(path)-1` cost once failed three criteria at once.
- `## Difficulty` must state (a) whether the data is real or synthetic and
  (b) who does this work in the real world. No decorative bold. Every number
  comes from `gate.json` or `controls.json`.
- `provenance.json`: which paper/benchmark defines the problem, where the
  instances come from, and the licence.

- **Render every gate number from gate.json.** The 2026-12-09 submission shipped README/instruction
  saying 1.05x while gate.json held 1.10x; a reviewer reading both sees a contradiction and
  well_specified / 	ask_readme fail. Generate the multiplier, the gate list and the control table
  from the evidence file instead of typing them.

## Local gates

Run all four; exit code 0 on every one before submitting:

```powershell
python tools/tb200b/opt_controls.py <pkg> --strict
python tools/tb200b/preflight_package.py <pkg> --json
python tools/tb200b/operators.py lint <pkg>
python tools/tb200b/visibility_check.py <pkg> --quiet
```

Or run the bundled wrapper:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File skills\cf-ideation-opt\verify.ps1 <pkg>
sh skills/cf-ideation-opt/verify.sh <pkg>
```

Before the last gate: delete `__pycache__`; keep `.sh` and Dockerfiles LF and
BOM-free; confirm `bench.py` passes with the reference and fails with the shipped
skeleton. `tools/tb200b/local_review.py <pkg>` is useful for format, oracle-nop
and contract checks, but its genre bar is stricter than the platform's: a local
genre failure is not automatically a platform failure, and vice versa.

## Local review

A platform review costs a slot and two to five hours of queue. `tools/tb200b/local_review.py` runs the
same four checks against the platform's own builder over SSH and returns the verdict in minutes - the
same 39 criteria, the same wording. Run it before every submit; it is the cheapest verdict available.

It can fail for infrastructure reasons ("Domestic build failed and overseas fallback is disabled").
That is a tooling failure, not a task failure: fall back to the platform, and record that you did.
A task that fails locally will fail remotely too, so never spend a slot to confirm a local fail.

## Submit, receipt, ledger

Always pass the task name as the third argument:

```powershell
python tools/tb200b/send.py handoff/algo/stages/b <label> <task>
```

Without the task name, `send.py` submits every package in the stage directory
that has green controls. That happened twice here (b11 and b14), burning slots.
After submitting, move the package out of the stage directory (`accepted/`,
`submitted/`, `stopped/`), otherwise the next batch picks it up again.

Read the verdict per task:

```powershell
python tools/tb200b/cf_lane_b.py results <run> --details
$py = Join-Path $env:TEMP 'tb200b-cf-0713\Scripts\python.exe'
& $py -B tools/tb200b/run_verdict.py <run>
```

Record the pass or the repair:

```powershell
$env:TB200_LEDGER='handoff/algo/ledger-b.json'
python tools/tb200b/week.py add --slot B-xx --task <task> --run run-xxxx --p0 0 --p1 1 --p2 0 --note "..."
```

Both backends can stall. If a run has no build log after about an hour, cancel it
and resubmit (B-07 waited four hours with only `k8s-attempt.json`). Labels
increment; never reuse one.

## Batch loop

A batch is always the same loop: pick N unused sources, measure the anchors, build, pass the four
gates, submit under one label, poll the receipts, record, seal. Only the driver differs.

- **On this lane:** `send.py` + `week.py` + `archive_lane.py` (D drives `pipe_d.py`).
- **This lane's numbers:** MAPF maps up to 141x162 with 8-30 agents; six tasks a batch.
- **One label per batch, never reused** - `cf review` re-reviews the whole folder, so a reused label
  pays for the previous batch again.
- At most six tasks per batch: one review run, one verdict, one ledger pass.
- If a slot is resubmitted, append the new run to `in_flight[].platform_runs` and keep what bytes the
  old run reviewed; "fixed and resubmitted" without that history loses its own evidence.

## Receipt failures

Read the failure, classify it, then decide. Half of the list is not fixable and resubmitting is a
wasted slot.

| Failed item | Look at | Fixable |
|---|---|---|
| `novel` / `difficult` / `agentic` / `scientifically_grounded` | which method the reviewer says clears the gate | **no** - discard or reshape; a shape verdict does not change on a rerun |
| `well_specified` / `instruction_clarity` | instruction numbers vs the truth file, key counts, instance counts | yes |
| `anti_cheat_robustness` / `verifier_execution_isolation` | uid drop, `chmod 700` on the reward directory, when truth is unlinked | yes, in the grader |
| `deterministic_reproducible` | any clock, RNG, float accumulation | yes - fix seeds, use integer arithmetic |
| `solvable` / oracle not 1 | re-run the shipped bytes locally first | yes, usually resources or contract |
| `format` / `oracle-nop` | archive layout, task name, timeouts | yes |
| only `difficult` remains | nothing - it is the shape | **no**; keep it as a P1 remnant and move on |

Queueing two to five hours per review is normal; do not read a long `running` as a failure.

## Scale and ceilings

- **Build cost:** every task here builds on a shared 2-core box. A small package is minutes; a large
  instance set is the better part of an hour, and CPU contention can double or quintuple it.
- **Grading budget:** 2 cpu / 4096 MB. The reference must finish every instance in a few hundred
  seconds, and a Python distance matrix at ~9,000 nodes is already near the memory limit.
- **`timeout_sec = 28800`** and whatever the instruction promises must match the toml;
  `expert_time_estimate_hours` is mandatory; `--k8s` only holds at cpus <= 2 and memory <= 4096 MB.
- **Known ceilings:** a total-distance objective or a minimum dominating set is cleared by the
  textbook solution, so `novel` and `difficult` both fail; tuning alpha cannot rescue `difficult`
  (alpha lives in 0.3-0.5, and the gate must stay at or above your own reference).

## Pitfalls

| pitfall | consequence | fix |
|---|---|---|
| `send.py` without the task name | the whole stage directory is resubmitted (b11, b14) | three arguments; move the package out afterwards |
| statement says waiting is free while the grader charges it | 3 rubric failures at once | rules and grader word for word |
| README keeps the template's old parameters or gate range | `task_readme` + `difficulty_explanation_quality` fail | render every number from `gate.json` |
| `__pycache__` in the package | `no_extraneous_files` fails | delete before the last gate |
| weak trivial anchor + 40%-of-gap gate | a no-search greedy clears the gate | `1.10 * reference`, or change instances |
| reference seeded by `CRC(id)` | seed scans and shipped numbers drift | use a fixed seed such as `Random(7)` |
| local reviewer's genre verdict | differs from the platform's | use it for contract/isolation only |
| same shape with a new map or new seeds | same genre verdict | change the decision problem or the model class |
| mojibake (a garbled character) in Markdown | typo/readme warnings | write UTF-8 directly, not via PowerShell 5.1 `Set-Content` |

## Checklist

Six mechanical checks, not four (see `handoff/algo/prompts/COMMON.md`, Mill): the reference runs twice and must agree with itself, the no-op/empty submission fails, **every trap fails**, every alternative passes, the naive route fails by at least 25%, and the `gate.json` formula matches `instances[].gate`. If a natural baseline clears the gate, discard the task - do not raise alpha.

- [ ] Sealed right after the receipt: `python tools/tb200b/archive_lane.py seal <pkg> --run <run-id> --p0 <n> --p1 <n>`, then `check` reports no drift. A repair needs a new run id and a new seal; `build` only bundles ready/reviewed packages.

- [ ] `provenance.json` names the paper and the instance source; the instruction never does.
- [ ] The natural greedy (nearest neighbour, due-date order, ratio sort) scores 0 on at least one
      graded instance - measured, not assumed.
- [ ] The `gate.json` formula string matches the arithmetic in `instances[].gate`; alpha is 0.4.
- [ ] `opt_controls.py --strict` gives 1/1/0/0 and the naive route is at least 25% worse.
- [ ] `preflight_package.py` 0 errors, `operators.py lint` 0 guards, `visibility_check.py` clean.
- [ ] The submission runs as nobody and the reward directory is chmod 700 before it starts.
- [ ] README has Difficulty / Reference solution / Verification, numbers rendered from `gate.json`.
- [ ] No `__pycache__`; every file in the package is referenced by the instruction or the grader.

## References

- Author contract: `handoff/algo/prompts/COMMON.md`
- Lane B brief: `handoff/algo/prompts/LANE-B.md`
- Licence and sources: `handoff/algo/LICENSE-FINDINGS.md`
- Ledger: `handoff/algo/ledger-b.json`
- Accepted skeleton: `handoff/algo/stages/b/accepted/mapf-dense-formation/`
