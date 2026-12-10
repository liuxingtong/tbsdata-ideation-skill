# Historical workflow

Historical examples and package-specific commands; use the current skill and author contract for new tasks.

---
name: cf-ideation-opt
description: Use when sourcing scientific optimisation tasks from papers (lane B).
---

# Lane B: authoring a paper-defined optimisation task

## Map

All four lanes produce scientific optimisation tasks. The lane identifies the source.

Use a documented model, meaningful constraints and a measured objective under an explicit budget. Choose the required artifact to fit the problem. For reusable methods, grade on held-out instances. The reference and an independent alternative must pass; the strongest cheap baseline must fail.

Record the scientific seed: original paper, dataset, benchmark family or upstream issue, plus its underlying problem. Check this identity across lanes. Related sources describing the same problem share a seed. New random seeds, sizes and parameter settings are variants. Similar task types from independent scientific sources are allowed.

**Source.** Paper-defined problem, mechanism or method.

Start with **Paper mining**, then **Source audit**, **Control roles** and **Gate and calibration**.

## What fails

Two ways to die, and they call for opposite responses. **A genre death** is the claim being false: the
reviewer found a method cheaper than `m` that clears `g`, or nothing scientific for `m` to be about. It
is a property of the (instances, gate, deliverable) triple, so editing cannot repair it. **A contract
death** is the claim never being tested: the package broke, the artifact was not where the grader
looked, the statement and the grader disagreed. It is a byte diff and is always repairable. Classify
before reading anything else - a contract death costs an hour, a genre death costs the family.

**The claim is a band with four sides.** For a minimisation task with a per-instance gate `g_i`:

```
cost(reference, i)   <= g_i   for all i     the band is not empty
cost(alternative, i) <= g_i   for all i     the band belongs to the class, not to one solver
cost(cheap, i)        > g_i   for some i    the band is not free, for every cheap method
g_i                  >= cost(reference, i)  never set the gate below your own witness
```

Line three is the one never run locally and always run in review. It is a **worst case over cheap
methods**, not an average over your reference. Apply the declared aggregate pass rule to every control.
With an all-instances rule, reject when a cheap method clears every gate; passing one instance alone
is not disqualifying. Report every instance, not only average improvement.

The cheap-method class `C` is finite and enumerable per task:

| member | what it is |
|---|---|
| constant | one vector, plan or scalar for every instance - the degenerate policy |
| greedy | the ordering a competent person writes from the statement in an hour, with no search |
| formula | a cheap closed-form or low-order fit that actually clears the gate; public equations alone are not a shortcut |
| lookup | the answer read from something shipped: a fixture, a log, `bench.py`, an upstream value |
| memorised | the public instances' answers, applied to the hidden ones |

`C` grows whenever the statement hands over more of the method and whenever the visible tree leaks. The
two rules measured here are lines two and three of the band, not separate rules:

- **the reference must beat the strongest one-line heuristic** - record it as `strongest_heuristic` in
  `authoring/evidence/gate.json` and require `strongest_heuristic > g`. A nearest-own-goal ordering
  tied the dense-MAPF reference on 8 of 8 hidden instances; that task passed because the reviewer did
  not try the ordering, which is luck rather than design.
- **an independent implementation must also clear every hidden gate.** On the shuffled-goal family the
  reference solved 10/10 while a differently structured solver failed 2/10: the feasible space was thin
  enough that only the author's priority order worked, and reviewers read that as "the author knows the
  answer", which is worse than a loose gate. Do not fix it by loosening `g` - the instances are brittle.

**Tightening the gate is a degenerate repair.** The band's width is `cost(cheap) - cost(reference)` on
the instances where the mechanism pays; `g` only chooses where to sit inside it. Lowering `g` converts
"a cheap method passes" into "nothing passes", possibly including the reference. Measured: after the
job-shop family moved from `trivial + 0.4*(reference - trivial)` to `1.10 * reference`, the "a greedy
clears all eight hidden gates" finding disappeared and the "small synthetic standard scheduling
problem" finding did not. If the band is too wide, reshape `I`.

**Before building**, write the claim in one sentence in `provenance.json` under `why_not_textbook`:
which mechanism, which instance structure makes it pay, and which method is the strongest one that
lacks it. If the sentence will not come, there is no claim and the task is a themed exercise.

## Paper mining

A source is not a topic; it is a **separation someone else already measured**. A paper that defines a
structured problem in order to compare algorithms reports, in its tables, how much its method gains
over the baselines it was written to beat. That margin is your band, pre-measured, on a distribution
you did not invent. The mining question is therefore not "is this interesting" but "**how wide is the
source's own separation, and would an agent plausibly occupy the weak side of it?**" A paper whose
ablation puts its contribution at 3% contains no band to sit a gate in.

Three sources that pay:

1. **A paper or benchmark that defines the model** - it states the decision, objective, constraints and
   instance distribution, and publishes instances or a generator: movingai for MAPF, JOB for join
   ordering, PSPLIB for RCPSP, OR-Library for scheduling and packing, TSPLIB/CVRPLIB for routing.
2. **A modelling-competition theme plus the papers behind it.** MCM/ICM problems (mathmodels.org,
   COMAP) are scenarios, not models: take the theme, then find one to three operations-research papers
   that formalise it. MCM 2016 D (airport security) -> checkpoint queueing and staffing (discrete-event
   simulation plus a staffing MILP); MCM 2017 C (truck platooning) -> platoon routing and coordination
   (multicommodity flow); MCM 2022 E (forest carbon) -> land-use allocation under a carbon objective.
   Use the papers for the model and the distribution; never copy the statement, data or figures.
3. **A new instance library whose paper documents the generator** and the best-known values.

**Most sources ship their own generator: take its distribution, not its instances.** A benchmark
paper usually publishes a generator plus the fifteen instances it used. Re-run its published
instances and the task measures memorisation, and any model that trained on the paper's numbers is
contaminated. Re-implement the generator from the parameters the paper states, draw your own seeds,
and keep the published instances out of both the task and the training set. The paper supplies the
*distribution*; our own code supplies the draws.

One line each: **which paper, which instance distribution, which baseline.** With any of the three
missing it is not a source yet, and if the paper only *uses* a textbook problem it is lane D's
material at best. A reskin of a standard model is dead on arrival however good the data.

Search routes that work from this workstation: Google Scholar, Semantic Scholar and arXiv for the
model name plus "benchmark" or "instances"; the benchmark sites themselves; the reference list of a
recent survey. Prefer a paper that reports its generator or a public instance set over one that
reports only results - the first can be rebuilt, the second can only be believed.

**Rule 0, which explains most of this lane's failures: the reference must be the source's method, not
the source's baseline.** Prioritised planning, EDD, hill climbing and list scheduling are what papers
compare *against*. Making one of them the reference sets `g` at a level a mechanism-blind method
already reaches, and the hard part collapses into one heuristic step (measured: a nearest-goal
ordering ties the B-01 reference, coordinate descent clears the staffing gate, EDD beats everything on
the deadline instances). Reproduce what the paper claims - CBS/PIBT, LNS, Lagrangian, the SOTA
metaheuristic - and calibrate against it. Then the paper's contribution *is* the separation
("strictly better than the greedy baseline"), a one-line heuristic cannot pass, and the difficulty
story becomes "match the state of the art", which is both true and checkable.

**Shape test, before building: write the "normally good" heuristic from the source's model and measure
it against the gate.** An hour here saves a review slot and a week. `What fails` names the band it has
to fail and the `strongest_heuristic` field to record.

**Record every candidate** in `authoring/provenance/sources-b.md`: URL, version, licence, accepted or
rejected, and why. A rejection written down once is a source no later session pays for twice.

## Source audit

Admission test - one missing line stops the candidate:

- **One deterministic scalar, recomputed by the verifier** from the delivered file, in seconds, on two
  cores: no clock, no network, no model at scoring time.
- **Instances you control** - they exist, or a fixed-seed generator you ship produces them, and there
  are enough for the batch you promised. Count before designing anything.
- **No reusable answer**: a published optimum, a leaderboard value, or - on a defect task - the patch
  itself on a visible path. If the number can be looked up instead of computed, the task measures
  lookup.
- **A licence that allows the use**, recorded as a string in `provenance.json`; where it is unclear,
  ship a generator and no upstream bytes.
- **A normally good heuristic cannot clear the gate.** Write it from the statement and measure it.

**Audit the claim, not the summary.** Every lane has buried a task by taking a source at face value: a
best-known value quoted for a different objective; "no proven optimum" taken from a 2019 paper; a fix
PR closed unmerged. Read the primary artefact. Then reconcile the instances - count, size,
distribution, units, and every recomputed total against the declared one. A header is a claim.

**Grounding has to terminate outside your code.** `scientifically_grounded` asks the reviewer to find
the thing they can independently verify. A generator is admissible for *instances* when the
distribution is the source's; it is not admissible for *values* when the process behind them is ours.
When both the problem and the numbers are invented there is nothing to check, and the criterion fails
by construction - the verdict is not about presentation: "a synthetic toy: five days generated from one
parametric model, six hidden days that are near-identical draws ... no real dataset, instrument, paper,
or research pipeline". Either the problem is a published benchmark's, or the data is somebody's
measured one, and the science lives somewhere the reviewer can name.

**Can it be recomputed from the bytes we ship**, deterministically, on two cores? Cover every rule the
source leaves open - what is free at time 0, ties, rounding, units - under `conventions`, with the
reading each one comes from.

**Record it, or it did not happen.** Download, count rows and fields, check ranges and determinism,
note the checksum or the generator command. A source you have not opened is `unverified`, and
`unverified` is not a candidate. `provenance.json` carries `source` (name, version, URL or DOI,
licence), `instances` (count, bytes), `conventions`, `measured`, and `why_not_textbook` - the
paragraph that earns `novel`, which belongs there and never in the instruction. If it will not fit in
one paragraph, the source is a textbook problem with a reskin.

## Package

Clone `handoff/algo/stages/b/accepted/mapf-dense-formation/` and change the instance generator, the
roles and the docs:

```
<task>/
  task.toml  instruction.md  README.md
  environment/{Dockerfile,.dockerignore,app/{instances.json,<entry>.py,bench.py,README.md}}
  tests/{Dockerfile,test.sh,grade.py,truth.json}
  solution/{<entry>.py,solve.sh}
  authoring/provenance/{build_instances.py,sources-b.md,provenance.json}
  authoring/evidence/{gate.json,controls.json,roles/{naive.py,alternative.py}}
```

Keep the grader skeleton, the Dockerfiles, `.dockerignore` and the `bench.py` shape unchanged; only
the domain logic changes. Every extra edit is a place the five gates stop reproducing.

**One contract, four places.** The artifact is the same file in `instruction.md` (what the agent
writes), `task.toml` (`artifacts = [{source = "/app/<entry>.py"}]`), `tests/grade.py` (`ENTRY` and the
`solve(...)` signature) and `solution/solve.sh` (what it copies into `/app`). The platform tests the
contract, not the intent: one package announced `/app/staffing.json`, graded `/app/staff.py` and had
`solve.sh` write the json - `oracle-nop` returned `oracle: expected 1.0, got 0.0` and took 16 rubrics
down with it.

**One core, three generated outputs.** The grader, the reference and the roles must be generated from
the same description of the model, together. They drift where nothing local can see it: when the
staffing model became variance-aware, `solution/` was regenerated and `grade.py` stayed a snapshot of
the old core, and the review answered "the stated grading model is not the executed grading model" -
`well_specified`. A copy of the model in a second file is a second source of truth, and it is a defect
even while the two happen to agree.

**One edit you must make:** the template's `authoring/provenance/build_instances.py` still writes the
pre-2026-12-09 bar, `trivial + alpha * (reference - trivial)`. Change that line to
`reference + alpha * (trivial - reference)` and carry `formula_direction: "reference_anchored"` in
`gate.json`, or the package ships the loose direction while this skill claims the strict one.

## Starter isolation

Whatever ships in `environment/` is a member of the cheap-method class until proven otherwise.
Isolation and difficulty are therefore **one measurement on two trees**: a leak adds to `C`, and adding
to `C` is exactly how `difficult` dies. Run the cheap-method sweep over what the agent can *see*, not
only over what it can write.

The three leaks that have cost slots:

- the reference implementation itself, or a comment that describes it;
- a helper that encodes the scoring - a bench script that calls the *solution* rather than the
  *objective*;
- a fixture with the answer filled in, or a log from a passing run.

The rule: the visible tree must be enough to **attempt** the task and not enough to **shortcut** it.
`visibility_check.py` catches the blunt cases; grep for the upstream patch text for the rest.

`bench.py` is the usual leak because it exists to give feedback: one package shipped the fitting
routine *and* the reference optimiser inside it, so `import bench; bench.reference_...` was the oracle
(`anti_cheat_robustness`: "bench.py contains reference_staffing, the exact oracle in solution/"). A
feedback loop may compute the cost of a plan; it must never contain the method that produces the
reference plan. The same review also noted that a constant plan passed - the same defect seen from the
other side, which is why the two sections sit next to each other.

## Grader and isolation

**Check the whole result contract before scoring.** Require exactly the expected nonempty set of instance IDs, one result per ID, valid dimensions and finite values. Reject empty, partial, duplicate or extra results; do not let `zip` silently shorten the test set. Recompute objectives in the parent from its own data, and exercise these malformed submissions through the shipped grader.

**Hidden state stays outside the submission process.** An objective bound method, closure, imported generator or readable descriptor can expose its parameters even when `truth.json` is protected. For hidden-oracle tasks use a parent/service-owned query protocol; enforce budget, domain and wall timeout there. Public optimisation inputs may be sent to the child, hidden parameters and scoring anchors may not. Verify filesystem/process isolation under the production identity; a same-user Windows replay proves protocol behavior only.

One principle: **the parent is the only trusted process.** Anything the submission reports is a claim,
and anything the submission can write is attacker-controlled.

- Read `truth.json` into memory, then `os.chmod(TRUTH, 0o000)`. Do not `unlink`: a second verifier run
  must still work.
- Run the submission as a child with
  `Popen(..., user=65534, group=65534, extra_groups=[], start_new_session=True)`. Copy the submission
  into the child's own `scratch/` (777); keep `/logs/verifier` root-only (700); send `stderr` to a
  file, never a pipe; `killpg` on timeout.
- The parent validates the answer and recomputes the objective itself. Never read a number reported by
  the submission. CTRF `start`/`stop` are valid millisecond timestamps; timestamps are metadata and never affect the score.

This `Popen(user=...)` harness is what made `anti_cheat_robustness` and `verifier_execution_isolation`
pass after the warehouse repair; a `preexec_fn` version was rejected as "not a robust child harness".
Read the boundary as a list of four things and their owners: the truth file, the reward directory, the
scratch directory, and the number.

## Control roles

Four roles, four measurements of the band - not four files to produce:

| role | measures | requirement |
|---|---|---|
| `reference` | the band is not empty | reward 1 |
| `alternative` | the band belongs to the class, not to one solver | reward 1, every hidden instance <= gate |
| `naive` | the band excludes the laziest legal shortcut | reward 0, measurably worse and failing the declared pass rule |
| `empty` | the reward file exists and defaults to zero | reward 0 |

An `alternative` that beats the reference is fine: it is evidence that `g` sits above a class rather
than above one implementation. An `alternative` that is a constant tweak of the reference measures
nothing - the point is a different algorithm family, and when it fails, the instances are brittle
rather than the gate being tight.

## Gate and calibration

**Freeze the evaluation design before measuring it.** For a generated hidden family, save the generator version, sampling rule and holdout manifest before running solvers. Report every sampled instance, including failures; never retain only seeds where the reference and alternative pass. Repeated runs on the same fixtures test repeatability, not generalisation. Compare stock solvers, short local search or restarts, and cheap model fitting at the same declared budget. A weak named baseline is not evidence that all cheap methods fail.

Write the same formula in `instruction.md`, `README.md` and `gate.json`:

```
lane default   gate = reference + alpha * (trivial - reference)   alpha in (0.3, 0.5), default 0.4
tightened      gate = 1.10 * reference                            B lane, 2026-12-09; family stopped
```

The first line is `COMMON.md`'s form and the only one for new builds: the bar sits `alpha` of the gap
**above** the reference, so a wider trivial-reference gap buys only `alpha` of extra room. Packages
built before that switch wrote `trivial + alpha * (reference - trivial)`, which lands lower on the same
gap and is looser; they keep their numbers and carry `formula_direction: trivial_anchored`. Do not mix
the two inside one batch, and for minimisation `gate >= reference` always holds.

**A named baseline is the better anchor when one exists.** The alpha form interpolates between our own
reference and a trivial plan, so the whole claim rests on how good our reference is. When the source
ships a standard tool that anyone can run - SciPy `Powell`, OR-Tools, the paper's released solver -
anchor on that instead: `gate = rho * baseline` with `rho < 1` for a minimisation, and record
`anchor` in `gate.json` (the tool, its version, the equal-budget condition). Our reference then has
one job, proving the anchor is beatable, and is no longer the source of the number.

This turns `difficult` from an argument into a measurement: either the submission beats SciPy at an
equal budget or it does not. Measured on a BBOB-style probe family at 200 evaluations per dimension,
the same CMA-ES reaches a median 0.17-0.30 of SciPy Powell's best on rastrigin, 0.04-0.21 on
schaffers and ~0 on ackley, while on sphere, ellipsoid and rosenbrock Powell wins outright. So the
anchor only buys difficulty where the standard tool is structurally weak - multimodal, rotated,
ill-conditioned landscapes - and on the families where it is strong there is no band to sit a gate
in. Probe the anchor before building; an hour of that replaces a review slot.

**Never reimplement the anchor.** A baseline we wrote ourselves, validated on nothing, came out
1e13% worse than SciPy's Powell on the same instances - every gate anchored on it would have been
free, and the task would have looked hard while measuring nothing. Ship the real tool (install it at
image build time) or validate the reimplementation against it on the exact families you ship, and
record the measured gap.

Both forms are only parameterisations of where to sit in the band; the arithmetic that decides anything
is the one in `What fails`. Calibrate through the real `tests/grade.py`, always, and always with the
five probes:

1. the strongest cheap baseline has reward 0 under the actual aggregate pass rule; report its gap and cost without imposing a universal percentage;
2. `alternative` is reward 1 on every hidden instance;
3. a **no-search greedy** and a **short hill climb**, written by you and never shipped, both fail;
4. for a vector decision (staffing, capacity, dispatch counts) **sweep the constant plans**: every flat
   vector in the plausible range must fail the declared aggregate pass rule. A constant that passes the whole task turns the task
   into "guess a number", and the review says so - "a constant [18]*32 clears all six hidden days" -
   failing `difficult`, `graded_instances_discriminate` and `essential_difficulty` together;
5. define a scientifically justified evaluation range before measuring solvers. Public and hidden instances share the model, but hidden parameters are independently sampled and frozen. A narrow operating regime is valid when the source supports it; narrowing around successful runs is outcome selection.

Probes 3 and 4 test the declared cheap-method list. Each method must fail somewhere in the fixed suite; report all cases. Do not infer robustness from repetitions of the same fixtures.

**A complete formula is necessary specification, not an automatic shortcut.** An explicit scientific model can still require difficult optimisation. Choose a solution vector, reusable solver, feedback policy or verifiable certificate according to the problem. Reject the design when a measured cheap method passes, not because the statement states its equations. If a reusable method is requested, test it on independently held-out instances; if a certificate is requested, verify its validity rather than matching the author's certificate.

## Instruction and docs

- `instruction.md`: the objective including rounding, the input schema, the delivery signature, the
  budget (28800 s to solve, 600 s to grade, 2 cores, no network, standard library), the gate formula,
  all-instances-or-zero, determinism. Every rule matches the grader word for word: a "waiting is free"
  sentence against a `len(path)-1` cost once failed three criteria at once.
- `## Difficulty` states (a) whether the data is real or synthetic and (b) who does this work in the
  real world. No decorative bold. Every number comes from `gate.json` or `controls.json`.
- `provenance.json`: which paper or benchmark defines the problem, where the instances come from, the
  licence, and the one-sentence claim.

**One generator, no hand-typed numbers.** A number that appears twice is a second source of truth, and
the copies drift silently: one submission shipped README and instruction at 1.05x while `gate.json`
held 1.10x, and a reviewer reading both sees a contradiction and fails `well_specified` and
`task_readme`. Render the multiplier, the per-instance gates and the control table from the evidence
file.

## Local gates

Run all five; exit 0 on every one before submitting:

```powershell
python tools/tb200b/opt_controls.py <pkg> --strict
python tools/tb200b/preflight_package.py <pkg> --json
python tools/tb200b/operators.py lint <pkg>
python tools/tb200b/visibility_check.py <pkg> --quiet
python tools/tb200b/check_gate_consistency.py <pkg>
```

Or run the bundled wrapper, which runs the same five:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File skills\cf-ideation-opt\verify.ps1 <pkg>
sh skills/cf-ideation-opt/verify.sh <pkg>
```

The fifth gate compares the multiplier written in README, instruction and provenance with `gate.json`
and recomputes every per-instance gate; it exists because two packages shipped `1.05x` in the docs and
`1.10x` in the evidence file, and only that check saw it.

Before the last gate: delete `__pycache__`; keep `.sh` and Dockerfiles LF and BOM-free; confirm
`bench.py` passes with the reference and fails with the shipped skeleton. `tools/tb200b/local_review.py
<pkg>` covers format, oracle-nop and contract, but its genre bar is stricter than the platform's: a
local genre failure is not automatically a platform failure, and vice versa.

## Local review

A platform review costs a slot and two to five hours of queue; `tools/tb200b/local_review.py` runs the
same four checks against the platform's own builder over SSH and returns a verdict in minutes, with the
same 39 criteria and the same wording. It is the cheapest verdict available, so run it before every
submit.

It can fail for infrastructure reasons ("Domestic build failed and overseas fallback is disabled").
That is a tooling failure, not a task failure: fall back to the platform and record that you did. A
task that fails locally will fail remotely too, so never spend a slot confirming a local fail.

- **Keep the package at the stage root while it is under review.** `send.py` scans only the immediate
  children of the stage directory; moving a package into `submitted/` before the receipt arrives makes
  the next submission fail with "no Harbor tasks ... named <task>". Archive after the receipt.
- **Submit one review per command.** Two `send.py` calls chained in a single shell line can fail with
  `max_concurrent_reviews must be an integer from 1 to 64`; the same packages go through fine one at a
  time.

## Submit, receipt, ledger

Always pass the task name as the third argument:

```powershell
python tools/tb200b/send.py handoff/algo/stages/b <label> <task>
```

Without it, `send.py` submits every package in the stage directory that has green controls - which has
happened twice here and burned the slots it submitted. After the receipt, move the package to
`accepted/`, `submitted/` or `stopped/`, otherwise the next batch picks it up again.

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

Both backends can stall: a run with no build log after about an hour should be cancelled and resubmitted
(one waited four hours with only `k8s-attempt.json`). Labels increment and are never reused.

## Batch loop

A batch is always the same loop - pick unused sources, measure the anchors, build, pass the five gates,
submit under one label, poll the receipts, record, seal. Only the driver differs: `send.py` + `week.py`
+ `archive_lane.py` here, `pipe_d.py` on lane D.

- **One label per batch, never reused** - `cf review` re-reviews the whole folder, so a reused label
  pays for the previous batch again.
- **At most six tasks per batch**: one review run, one verdict pass, one ledger pass. Batching exists
  only to amortise the queue.
- **This lane's working size:** MAPF maps up to 141x162 with 8-30 agents.
- **If a slot is resubmitted**, append the new run to `in_flight[].platform_runs` and keep the bytes the
  old run reviewed. "Fixed and resubmitted" without that history destroys its own evidence.

## Receipt failures

Classify by one question: **is this verdict a property of the (instances, gate, deliverable) triple, or
of the bytes?** A triple verdict does not change on a rerun, so resubmitting it only spends a slot.

| Failed item | Look at | Fixable |
|---|---|---|
| `novel` / `difficult` / `agentic` / `scientifically_grounded` | which method the reviewer says clears the gate | **no** - discard or reshape; a shape verdict survives a rerun |
| `well_specified` / `instruction_clarity` | instruction numbers against the truth file, key counts, instance counts | yes |
| `anti_cheat_robustness` / `verifier_execution_isolation` | uid drop, `chmod 700` on the reward directory, whether hidden state is inaccessible | yes, in the grader |
| `deterministic_reproducible` | any clock, RNG, float accumulation | yes - fixed seeds, integer arithmetic |
| `solvable` / oracle not 1 | re-run the shipped bytes locally first | yes, usually resources or contract |
| `format` / `oracle-nop` | archive layout, task name, timeouts | yes |
| only `difficult` remains | nothing - it is the shape | **no**; keep it as a P1 remnant and move on |

**A genre verdict is a sample from `C` at the price of a slot.** The reviewer names the method they used
to beat you, which is a member of `C` you did not enumerate. The response is not to patch the instance
it beat: add that method to the probe set, generalise it to its family, and re-measure the whole family.
A neighbourhood of the reviewer's method is always untested, and the next reviewer will find it.

Two verdicts that are not about the task, both seen on 2026-12-10:

- **zombie run.** `cf results <run>` says `running`, `cf status` does not list the run at all, and
  `cf cancel <run>` answers `0 queued cancelled; 0 running stopping`. The run is gone server-side while
  the results endpoint holds its old state - resubmit, do not wait.
- **mid-rollback platform.** `rubrics` errors after three attempts with `FileNotFoundError:
  .../maintenance/rollback-<id>/.../terminal-bench-science.toml` while `format`, `oracle-nop` and
  `ngrams` pass: the reviewer's own taxonomy file is missing during a maintenance rollback. Check
  another lane's fresh run - if its `rubrics` produced criteria, the service is back.

Queueing two to five hours per review is normal; do not read a long `running` as a failure.

## Scale and ceilings

- **Build cost:** every task builds on a shared 2-core box. A small package is minutes; a large instance
  set is most of an hour, and CPU contention can double or quintuple both.
- **Grading budget:** 2 cpu / 4096 MB. The reference must finish every instance in a few hundred
  seconds; a Python distance matrix at ~9,000 nodes is already near the memory limit.
- **`timeout_sec = 28800`**, and whatever the instruction promises must match the toml;
  `expert_time_estimate_hours` is mandatory; `--k8s` only holds at cpus <= 2 and memory <= 4096 MB.
- **Known ceilings:** an objective whose optimum is attained by the textbook algorithm - total distance,
  minimum dominating set - cannot carry a necessity claim, so `novel` and `difficult` both fail and no
  packaging helps. Alpha cannot rescue it either: alpha lives in 0.3-0.5 and the gate must stay at or
  above your own reference, so there is no room to manufacture a band by arithmetic.

## Pitfalls

| pitfall | consequence | fix |
|---|---|---|
| `send.py` without the task name | the whole stage directory is resubmitted | three arguments; move the package out afterwards |
| statement says waiting is free while the grader charges it | 3 rubric failures at once | rules and grader word for word |
| a number typed into README as well as `gate.json` | `task_readme` + `difficulty_explanation_quality` fail | render every number from the evidence file |
| `__pycache__` in the package | `no_extraneous_files` fails | delete before the last gate |
| weak trivial anchor + alpha-of-the-gap gate | a no-search greedy clears the gate | reshape the instances; tightening only hides it |
| reference seeded by `CRC(id)` | seed scans and shipped numbers drift | a fixed seed such as `Random(7)` |
| the local reviewer's genre verdict | differs from the platform's | use it for contract and isolation only |
| the same shape with a new map or new seeds | the same genre verdict | change the decision problem or the model class |
| mojibake in Markdown | typo and readme warnings | write UTF-8 directly, not via PowerShell 5.1 `Set-Content` |
| CRLF in `solve.sh` / `test.sh` | "cannot execute: required file not found" | write the shell files as bytes with LF |

## Checklist

Six mechanical checks, not four (see `handoff/algo/prompts/COMMON.md`, Mill): the reference runs twice
and agrees with itself, the no-op submission fails, **every trap fails**, every alternative passes, the
naive route fails the declared pass rule, and the `gate.json` formula matches `instances[].gate`. If a natural
baseline clears the gate, discard the task - never raise alpha.

- [ ] The claim is one sentence in `provenance.json`, and `C` was enumerated against it in writing.
- [ ] `strongest_heuristic` is recorded and is worse than the gate; an independent alternative clears
      every hidden instance.
- [ ] The source supports the evaluation range; the unscreened holdout was frozen before solver measurement.
- [ ] The deliverable fits the scientific task, and cheap methods fail under its complete public contract.
- [ ] Sealed right after the receipt: `python tools/tb200b/archive_lane.py seal <pkg> --run <run-id>
      --p0 <n> --p1 <n>`, then `check` reports no drift. A repair needs a new run id and a new seal.
- [ ] `provenance.json` names the paper and the instance source; the instruction never does.
- [ ] The natural greedy (nearest neighbour, due-date order, ratio sort) scores 0 on at least one graded
      instance - measured, not assumed.
- [ ] `opt_controls.py --strict` gives 1/1/0/0, the naive route fails the declared pass rule, and
      `check_gate_consistency.py` is clean.
- [ ] `preflight_package.py` 0 errors, `operators.py lint` 0 guards, `visibility_check.py` clean.
- [ ] The submission runs as nobody and the reward directory is chmod 700 before it starts.
- [ ] README has Difficulty / Reference solution / Verification, numbers rendered from `gate.json`.
- [ ] No `__pycache__`; every file in the package is referenced by the instruction or the grader.

## References

- Current shared author contract (bundled): [author-contract.md](references/author-contract.md). Read this before using historical template examples.

- Author contract: `handoff/algo/prompts/COMMON.md`
- Lane B brief: `handoff/algo/prompts/LANE-B.md`
- Licence and sources: `handoff/algo/LICENSE-FINDINGS.md`
- Ledger: `handoff/algo/ledger-b.json`
- Accepted skeleton: `handoff/algo/stages/b/accepted/mapf-dense-formation/`
