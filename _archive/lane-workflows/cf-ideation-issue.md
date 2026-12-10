# Historical workflow

Historical examples and package-specific commands; use the current skill and author contract for new tasks.

---
name: cf-ideation-issue
description: Use when sourcing scientific optimisation tasks from upstream issues (lane E).
---

# Lane E: scientific optimisation from upstream issues

## Map

All four lanes produce scientific optimisation tasks. The lane identifies the source.

Use a documented model, meaningful constraints and a measured objective under an explicit budget. Choose the required artifact to fit the problem. For reusable methods, grade on held-out instances. The reference and an independent alternative must pass; the strongest cheap baseline must fail.

Record the scientific seed: original paper, dataset, benchmark family or upstream issue, plus its underlying problem. Check this identity across lanes. Related sources describing the same problem share a seed. New random seeds, sizes and parameter settings are variants. Similar task types from independent scientific sources are allowed.

**Source.** A real upstream issue exposing an optimisation bottleneck or a method failure. New production follows E-O. Existing E-n repair instructions below support maintenance of legacy packages.

New tasks use the E-O method path; E-n repair examples below are legacy maintenance only. Start with **Defect mining**, then **Source audit**, **Control roles** and **Gate and calibration**.

## What fails

Everything else in this guide follows from these. If a design breaks one of them, it will fail review.

| Rule | Why | In practice |
|---|---|---|
| The parent process owns every observation and the reward | A submission that writes its own observations can fake a perfect score | The child returns one value per call; the scenario, the checks and the reward stay in the parent |
| Reusable-method claims need unseen evaluation instances | Memorising public answers does not show transfer | Freeze independent instances before measurement. Static solution/certificate tasks may expose the full instance and grade feasibility and quality directly |
| `truth.json` is locked, not deleted | The verifier may run twice in one container | `os.chmod(TRUTH, 0o000)`; never `unlink` |
| Every requirement is decidable from what the grader observes | A requirement the evidence cannot settle is not a requirement: it can be satisfied vacuously, and a reviewer will show how | For each clause of the contract, name the observation a violation would change. If no observation can exist, the clause does not belong in the contract |

## Defect mining

For new E-O production, source a documented optimisation failure and its accepted upstream improvement. Record the scientific model, failed baseline, evaluation budget and improved method. A bug-report title alone does not ground an unrelated optimisation exercise.

The E-n defect-repair workflow below is for maintaining existing packages.

**Accept a candidate only if all five hold:**

1. **An accepted upstream change.** Verify a merged PR, or a direct commit reachable from the project release/main branch. Record the exact commit and what it fixes. A closed issue or unmerged PR alone proves nothing.
2. **The fix addresses the cause.** A fix that only adds a timeout, retry or sleep has nothing to
   grade.
3. **It fits one container:** 2 CPU, 4096 MB, no network, no GPU, no privileges.
4. **The failure is deterministic after you shape it.** The buggy code must fail 20 runs out of 20.
5. **The build is cheap.** If the image takes 40+ minutes to compile (Envoy, ClickHouse, DuckDB
   from source), drop it.

**Two shapes come out of this lane.**

- **E-n, repair.** A defect with a merged fix; the agent repairs the shipped code; the suite is a
  sequence of behavioural scenarios.
- **E-O, method.** An issue showing that an existing method is not good enough (too slow, does not
  converge, unsafe under a stated envelope, loses to a competitor inside a budget) with a merged
  change that shows a better method exists. The agent implements the method; the suite is a family
  of hidden instances scored against an anchor gate.

The five conditions above hold for both, with two substitutions for E-O: condition 2 becomes "the
merged change is a better method, not a timeout or a retry", and condition 4 becomes "on a prespecified instance family, report the baseline and successful methods at equal budgets; do not select seeds by outcome".

**How to find candidates** (full ledger in `references/sources.md`):

1. Search symptoms, not project names: `hang`, `deadlock`, `never returns`, `100% CPU`, `stuck`,
   `leak`. Adding `repro` to the query finds better issues than adding `bug`. For E-O the vocabulary
   is the language of a method losing: `too slow`, `scaling`, `fails to converge`, `outperform`,
   `regret`, `budget`, `worse than`; the merged fix is usually a changed algorithm, not a changed
   line.
2. Use the GitHub search API with `is:issue+deadlock+in:title&sort=reactions`. Sort by reactions,
   not by date.
3. Confirm the fix in three calls: `/issues/N` -> `/timeline` for the fixing PR number ->
   `/pulls/N` for `merged`, `merged_at`, `merge_commit_sha`.
4. If the issue text has no PR, find it another way: search PRs for the issue number, read the
   commit mirror, read the release notes, or find a downstream upgrade PR that names the issue.
5. Turn "sometimes" into "always": fixed interleaving, fake clock, injected failure, shrunken
   topology, or tightened parameters.

**Do not bother with**: Kafka, PostgreSQL, MySQL and SQLite (they do not take GitHub issues, so
there is no issue-plus-PR pair); TiKV `deadlock` hits (all bot-filed CI flakes); third-party CVE
proof-of-concept repos.

**Facts decay; verify at the moment of use.** A merge, a version or a licence checked while mining is
a hypothesis by the time you submit. Two sources on this lane were recorded as merged and were closed
unmerged when re-checked later; one package was parked for it.

MSynth builds RL tasks from real software failures. We are not training a model, but its four
sourcing pipelines map onto this lane almost one-to-one, and two of them we were not using.

| Pipeline | What MSynth does | What we do with it |
|---|---|---|
| **Standard** | mine merged PRs, keep only those whose tests change deterministically (F2P / M2P / P2P), synthesise a solution-agnostic spec | **already core**: condition 1 (a merged fix exists) is this pipeline. Add the discipline it implies: the test the PR added *is* our hidden F2P sequence - port it, do not invent one |
| **Weak category** | find the capability gap, synthesise tasks toward it | **new**: pick the next defect by the rubric that failed last. `agentic` failed? choose a defect that needs multi-step exploration, not a one-file swap. `well_specified` failed? choose one with a crisper contract, not a fuzzier symptom |
| **Failure-pattern mining** | abstract the failure to `(Context, Trigger, Expected behaviour)` and re-create it in a matching repo | **new, and the most valuable**: record that triple in `provenance.json` and build the service around it. The trigger must be a *named* event, not "sometimes under load" |
| **Workspace replay** | replay an authorised workspace snapshot as the starting image | **mostly closed to us** (no user workspaces), but the honest version is available: ship a **public repo at the commit before the fix**, when it is small enough |

### Trigger calibration applies hardest here

Stolen from MSynth verbatim: if repeated runs of the *agent-visible* code cannot reproduce the
failure, the task is discarded. Never crank the harness until it fails. Our bar is 20 out of 20;
a defect that reproduces 3 times in 20 is a defect we cannot grade, however interesting.

### The pipeline mix rule

MSynth trains on `standard + targeted`, never targeted alone, or the model loses the general
distribution. Same trap here: a lane that is 100% asyncio lock-order bugs measures one skill and
nothing else. **No single failure class above a third of the lane's quota** - the cheapest way to
police this is the `claim` line on the shared board.

### Anti-hack packaging, the E version

MSynth strips git history so the fix cannot be recovered. We ship no history at all, so the leaks
are different and easier to miss:

- the fix, the patch, or the upstream comment that explains the bug, anywhere under `environment/`;
- the issue title or number in a file name, a docstring or a log line;
- the failing test, or its name, reachable from the agent image;
- a `README`/`bench.py` that demonstrates the *correct* behaviour on the trigger input.

`visibility_check.py` catches the blunt ones. Grep `environment/` for the upstream patch text
before you submit - it is cheaper than a review slot.

## Source audit

A candidate is not a source until it passes the admission test, and it has not been audited until
you have opened the bytes and reconciled them. Both happen before any package work.

**Admission test - one missing line stops the candidate:**

- **One deterministic scalar, recomputed by the verifier** from the delivered file, in seconds, on
  two cores: no clock, no network, no model at scoring time.
- **Instances you control**: they exist, or a fixed-seed generator you ship produces them, and
  there are enough of them for the batch you promised. Count them before designing anything.
- **No direct shortcut to the required artifact**: inspect public solutions, fixtures and patches. A published optimum alone is not a feasible solution or certificate. Reject when lookup supplies the required artifact without the intended work.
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

| The agent delivers | The grader is | Use for |
|---|---|---|
| A Python program the grader calls step by step | **Parent-driven calls.** The parent sends one call, the child answers with one value, the parent judges. Each call is capped at 5 s inside the child. | Services and state machines (E-01, E-05) |
| A module the grader imports and calls once | **Unseen instance.** The child runs `run(calibration_path, holdout_path)`; the verifier passes instance B, never A. | Measurement pipelines plus a defect (E-23…E-30) |
| A program implementing a method, run on instances | **Instance family and an anchor gate.** The verifier runs the program on hidden instances, scores the objective, and compares it with the recorded per-instance gate (see Gate and calibration). | Optimisation-shaped tasks (E-O) |

Pick one before writing code; half of the grader depends on it.

**Scaffold.** ```bash
cp -r handoff/sysdebug/stages/e/rtd-lead-cache handoff/sysdebug/stages/e/<new-task>
python handoff/sysdebug/stages/e/_notes/e_gate.py handoff/sysdebug/stages/e/<new-task> --quick
```

The layout you must end up with:

```
<task>/
  task.toml  instruction.md  README.md
  environment/{Dockerfile,.dockerignore,app/{<entry>.py,README.md,INCIDENT.log,data/}}
  tests/{Dockerfile,test.sh,grade.py,truth.json,calibration.csv,heldout.csv}
  solution/{<entry>.py,solve.sh}
  authoring/provenance/{build_data.py,build_roles.py,build_truth.py,provenance.json}
  authoring/evidence/{gate.json,controls.json,roles/}
```

Change the data model, the reference fix, the diagnosis vocabulary and the docs. Keep the harness.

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

**Check the whole result contract before scoring.** Require exactly the expected nonempty set of instance IDs, one result per ID, valid dimensions and finite values. Reject empty, partial, duplicate or extra results; do not let `zip` silently shorten the test set. Recompute objectives in the parent from its own data, and exercise these malformed submissions through the shipped grader.

**Hidden state stays outside the submission process.** An objective bound method, closure, imported generator or readable descriptor can expose its parameters even when `truth.json` is protected. For hidden-oracle tasks use a parent/service-owned query protocol; enforce budget, domain and wall timeout there. Public optimisation inputs may be sent to the child, hidden parameters and scoring anchors may not. Verify filesystem/process isolation under the production identity; a same-user Windows replay proves protocol behavior only.

Start from the skeleton in a passing package and keep these properties:

- Read `truth.json` into memory, then `chmod 000`. Never delete it.
- Run the submission in a child process: `start_new_session=True`, drop to `setuid(65534)` when root, pass a minimal environment. On Windows add `SystemRoot`, `windir`, `TEMP`, `TMP` or `import asyncio` fails.
- Create the output directory with mode 700 before the child starts. Only the parent writes the reward.
- CTRF timestamps use valid start/stop milliseconds. Keep them out of the objective and reward calculation.
- On timeout, `killpg` inside `try/except OSError`.
- Parent-driven shape: the parent owns the scenario list and sends `{op, ...}`; the child returns `{value}` only.
- Unseen-instance shape: the child imports the module and calls `run(...)`; the verifier copies instance B into a scratch directory the agent cannot see.
- **Observations must separate implementations, not merely record outputs.** Two designs that differ in
  the property under test but agree on every value the suite collects are indistinguishable to it. Choose
  observations that co-vary with the property - trace labels, state counters, digests - and prove the
  separation by shipping the near-miss as a control route. A one-line cheat that still scores 1 is
  evidence that the observation set is too weak, not that the rule was unclear.
- **Grading is a pure function of (submission, truth).** Time, scheduling and I/O order are inputs, not
  ambient conditions: pass them in explicitly (a clock op, a parent-owned call order) so the same bytes
  produce the same verdict on any machine and any load.

## Control roles

For legacy **E-n** packages, these routes are repairs:

- **reference (1):** the real fix, at the root cause;
- **alternative (1):** a different correct repair (different lock, different state layout), written
  from the symptom before the grader is opened;
- **naive (0):** the cheap wrong fix - wrap the call in `try/except` and return success, widen a
  timeout, or turn the hang into a crash;
- **empty (0):** no submission at all. For this lane the original buggy file is the "no-op", and it
  must score 0 as well.

For **E-O** the four routes are methods, not repairs:

- **reference (1):** the method you ship;
- **alternative (1):** a structurally different method that also clears the gate (a different family of
  solver, not the same search with different constants);
- **naive (0):** the strongest cheap legal method, including the reported baseline and current stock solvers;
- **empty (0):** missing or empty submission; also reject empty result batches.
- **shortcut (0):** public-instance lookup, generator enumeration, hidden-object inspection and cheap family fitting. These controls supplement independent held-out generalisation checks.

If the naive route and the reference route score the same, the grader is measuring the harness, not
the repair.

## Gate and calibration

**Freeze the evaluation design before measuring it.** For a generated hidden family, save the generator version, sampling rule and holdout manifest before running solvers. Report every sampled instance, including failures; never retain only seeds where the reference and alternative pass. Repeated runs on the same fixtures test repeatability, not generalisation. Compare stock solvers, short local search or restarts, and cheap model fitting at the same declared budget. A weak named baseline is not evidence that all cheap methods fail.

```bash
python handoff/sysdebug/stages/e/_notes/_role_errors.py handoff/sysdebug/stages/e/<task>
```

`build_truth.py` must produce `tests/truth.json` by running the reference solution through the **real grader**, never by hand. Both instances (A and B) are generated by the same model with different seeds.

`build_roles.py` derives the control routes from the shipped file by replacing only the broken part. The gate expects:

| Route | What it is | Reward |
|---|---|---|
| `reference` | The fix you ship in `solution/` | 1 |
| `alternative` | A different mechanism that also fixes it | 1 |
| `naive` | The laziest wrong fix | 0 |
| `shipped` / `original` | The file the agent starts from | 0 |
| `static` | Returns answers copied from instance A | 0 |
| `cubic` / `linear-only` | Fits the data with the wrong model (measurement tasks) | 0 |
| `fabricator` | Writes its own observations and exits | 0 |

Set the tolerance to at least 3× the worst reference error, and check that the shipped route is at least 1.5× outside it.

For **E-O**, record the objective direction, budget, baseline, reference and actual gate for each instance. Build anchors and replay all methods through the real grader. Verify that the two independent methods pass and the strongest cheap method fails on the frozen family. The old budgeted-dfo pilot is not a validated template: object inspection and cheap polynomial fitting both pass its shipped grader. Repair isolation and demonstrate a real method gap before reusing it.

## Instruction and docs

- `instruction.md`: inputs, available observations, budget, constraints, deliverable and acceptance criteria. Include the scientific equations needed to define the problem; do not prescribe the solution. Diagnosis vocabulary applies only to legacy repair tasks. Every "must" needs a matching check.
- The diagnosis vocabulary must be mutually exclusive: each decoy must be provably absent from the graded data, and one factual sentence in the instruction must rule out the ambiguity.
- `app/README.md` is read by the agent: describe the instrument, the data and the contract. Never say how the defect should be fixed.
- Every number in `README.md` (check count, tolerance, measured errors) must match `truth.json`, `grade.py` and `controls.json`.
- **State what must hold, never how to reach it.** Naming the mechanism - an order, a step, the fix
  itself - converts the task into transcription: the reader no longer has to diagnose anything, and the
  difficulty verdict follows.
- **A contract is complete only when every conforming implementation is accepted and every
  non-conforming one rejected.** Anything the expected output depends on - numbering, ordering, ties,
  what survives a transition - is either written down or not tested.
- **The documentation is derived from the suite, not remembered.** Counts, lifecycle wording and
  evidence files drift the moment the grader changes; regenerate them, or they become claims the
  reviewer checks line by line.

## Local gates

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File skills\cf-ideation-issue\verify.ps1 <task>
```

or, on Linux:

```bash
sh skills/cf-ideation-issue/verify.sh <task>
```

This runs `e_gate.py`: hygiene, preflight, controls, lint, visibility, replay of every route 20 times, and the CTRF check. Exit code 0 means every gate is green.

The `lint` gate also runs `_notes/doc_lint.py`, which catches the text defects that cost most receipts:
a count word that disagrees with the CSVs or `truth.json`, a tolerance claim that disagrees with truth,
a relative path in the instruction, and a hint in an agent-visible file (`must not enter the fit`,
`the pipeline is supposed to`, an enumeration of non-repairs). Run it alone with
`python handoff/sysdebug/stages/e/_notes/doc_lint.py --all`.

| Symptom | Fix |
|---|---|
| `hygiene` red, missing COPY source | The Dockerfile copies a file that does not exist; correct the path |
| `hygiene` red, BOM or CRLF | Rewrite the file as UTF-8 without BOM, LF endings; delete `__pycache__` |
| preflight `stale-slug` | `task.toml` name must equal the directory name |
| `reference` scores 0 | The reference was written against the wrong contract; run it once by hand |
| `naive` or `shipped` scores 1 | The scenarios do not trigger the defect, or the tolerance is too wide |
| `static` scores 1 | The grader is using data the agent has seen; add instance B |
| Second run raises `FileNotFoundError` | `truth.json` was deleted; use `chmod 000` |
| `reference` fails only sometimes | The tolerance is below the measurement noise; widen it or fix the model |

## Local review

A platform review costs a slot and two to five hours of queue. `tools/tb200b/local_review.py` runs the
same four checks against the platform's own builder over SSH and returns the verdict in minutes - the
same 39 criteria, the same wording. Run it before every submit; it is the cheapest verdict available.

It can fail for infrastructure reasons ("Domestic build failed and overseas fallback is disabled").
That is a tooling failure, not a task failure: fall back to the platform, and record that you did.
A task that fails locally will fail remotely too, so never spend a slot to confirm a local fail.

## Submit, receipt, ledger

Only after exit code 0:

```bash
python tools/tb200b/send.py handoff/sysdebug/stages/e <label> <task>
```

The third argument is required. Without it the whole stage directory is uploaded again. Labels are used once each (`algo-e-bN`).

Read the receipt and record it:

```powershell
& $py -B handoff/sysdebug/stages/e/_notes/verdict.py <RUN>
python handoff/sysdebug/stages/e/_notes/record_run.py <SLOT> <RUN>
```

The verdict comes from `results[0].checks.<criterion>` (`outcome` and `explanation`). `references/receipt-outcomes.md` maps each recurring verdict to the fix. Queue time is measured in hours.

Update `handoff/sysdebug/ledger.json`: one entry per task with slot, task, run, P0 list, P1 list and a note. A resubmitted package makes the old run id void; write down why.

**Slot naming.** Repair tasks keep `E-<n>`; method tasks are `E-O<n>` (O for objective). The
`shape` field in the ledger is `S1`/`S2`/`S3` for repairs and `S4-method-gate` for E-O, and an E-O
entry also records `trivial`, `reference` and `gate` for the instance it was calibrated on.

**How this lane counts (user ruling, 2026-12-09).** An entry counts when it carries `counted: true`
and a platform run whose `format`, `oracle-nop` and `ngrams` passed. For this lane the P0 exemption
covers `scientifically_grounded` - a reviewer will keep failing a defect-repair task for not being a
research result, and that is a genre judgement, not a defect in the package. **P1 is recorded, not
capped**: write the exact `p1_items` into the entry, and fix the contract ones
(`test_instruction_alignment`, `do_not_modify_enforced`, `outcome_verified`, `task_readme`,
`verification_explanation_quality`) at the next resubmission - they are wording and checks, not the
shape of the task. The eight slots booked this way are listed in the plan doc, so nobody has to
infer the rule from a ledger.

## Batch loop

A batch is always the same loop: pick N unused sources, measure the anchors, build, pass the four
gates, submit under one label, poll the receipts, record, seal. Only the driver differs.

- **On this lane:** `send.py` + `week.py` + `archive_lane.py` (D drives `pipe_d.py`).
- **This lane's numbers:** a trimmed service is under ~30 files; the 20-in-a-row bar costs minutes per task.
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
| `anti_cheat_robustness` / `verifier_execution_isolation` | uid drop, `chmod 700` on the reward directory, whether hidden state is inaccessible | yes, in the grader |
| `do_not_modify_enforced` / `test_instruction_alignment` | the claim was met vacuously: nothing the suite observes could have contradicted it | yes, if the property matters: give it an observation. If it does not, the claim was decoration |
| `well_specified` while a plausible alternative fails | the expected output depends on a convention the contract leaves open | yes - pin the convention or stop testing it |
| `deterministic_reproducible` | the suite samples the environment instead of controlling it | yes - make time, scheduling and order explicit inputs |
| `deterministic_reproducible` | any clock, RNG, float accumulation | yes - fix seeds, use integer arithmetic |
| `solvable` / oracle not 1 | re-run the shipped bytes locally first | yes, usually resources or contract |
| `format` / `oracle-nop` | archive layout, task name, timeouts | yes |
| only `difficult` remains | nothing - it is the shape | **no**; keep it as a P1 remnant and move on |
| `essential_difficulty` on an E-O task | a generic heuristic clears the gate | yes - tighten the gate or move to the instance family where the baseline fails |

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

| Symptom | Cause | Fix |
|---|---|---|
| The submission hangs the harness instead of failing it | the grader waits on the defect path | every child gets a hard timeout; a timeout is a failure, not an error |
| A "fix" that swallows the request scores 1 | regression cases are missing | add cases where the correct behaviour is a returned error or a rejected request |
| Two runs of the same wrong submission disagree | the trigger was probabilistic | pin the interleaving; 20 out of 20 is the bar |
| `anti_cheat_robustness` fails | the submission runs as root and the reward directory is writable | drop to uid 65534, chmod 700 before it starts |
| `scientifically_grounded` fails | the task is "fix a bug" with no diagnosis | require `diagnosis.json`: the broken invariant and the transition that first breaks it |
| `novel` fires | the issue id, repo name or an upstream snippet reached the instruction | keep them in provenance only |
| Passes locally but oracle is 0 on the platform | `solve.sh` copies a file the image does not have | run `solution/solve.sh` end to end and check the exit code |
| A reviewer satisfies the contract without doing the work | the observation set cannot separate the two implementations | add the observation that co-varies with the property, then re-run the cheat as a control route |
| Instrument bias: a slow case is replayed fewer times than the others | the gate bounds wall time, and cost is not uniform across routes | keep every case inside the per-case budget so the schedule is the same for all of them; measure the slow one separately |
| A recorded fact is stale | provenance is written once and read later, but merges, versions and licenses change | re-verify the fact at the moment of use, not at the moment of capture |

## Checklist

Six mechanical checks, not four (see `handoff/algo/prompts/COMMON.md`, Mill): the reference runs twice and must agree with itself, the no-op/empty submission fails, **every trap fails**, every alternative passes, the naive route fails the declared pass rule, and the `gate.json` formula matches `instances[].gate`. If a natural baseline clears the gate, discard the task - do not raise alpha.

- [ ] Sealed right after the receipt: `python tools/tb200b/archive_lane.py seal <pkg> --run <run-id> --p0 <n> --p1 <n>`, then `check` reports no drift. A repair needs a new run id and a new seal; `build` only bundles ready/reviewed packages.
Name the three test signals when you write the grader: **F2P** (the failing sequence now passes), **M2P** (the new contract cases pass) and **P2P** (the regressions still pass). The original buggy file is this lane's no-op and must score 0.


- [ ] The shipped code scores 0 on every scenario, 20 runs out of 20.
- [ ] The reference and the alternative score 1, 20 out of 20.
- [ ] `static` and `fabricator` score 0.
- [ ] The verifier runs twice in the same container and writes a reward both times.
- [ ] The diagnosis vocabulary is mutually exclusive and every decoy is provably absent.
- [ ] Every clause of the contract has an observation that a violation would change, and the obvious
      vacuous satisfaction of it fails.
- [ ] The verdict is a pure function of the submission and the truth: no ambient time, scheduling or
      I/O order.
- [ ] Every convention the expected output depends on is stated in the instruction.
- [ ] `e_gate` exits 0.
- [ ] After review, at most two P1 criteria remain and each one is a genre verdict (`difficult` / `novel` / `agentic`); every mechanical P1 (`well_specified`, `test_instruction_alignment`, `do_not_modify_enforced`, `instruction_clarity`, `typos`, `resource_configuration`, `*_explanation_quality`, `task_readme`) is fixed before the next submission.
- [ ] Method shape only: the baseline scores 0 on the family, the alternative scores 1, `bar /
      reference <= 1.9`, and the overfit route misses on the hidden instances.
- [ ] The ledger has the run id and the receipt's P0/P1 lists.

## References

- Current shared author contract (bundled): [author-contract.md](references/author-contract.md). Read this before using historical template examples.

- `references/sources.md` — defect ledger: used, verified-not-used, rejected.
- `references/receipt-outcomes.md` — recurring rubric verdicts and their fixes.
- `verify.ps1` / `verify.sh` — run the seven gates on one or more packages.
