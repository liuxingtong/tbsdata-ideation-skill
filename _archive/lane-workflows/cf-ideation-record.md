# Historical workflow

Historical examples and package-specific commands; use the current skill and author contract for new tasks.

---
name: cf-ideation-record
description: Use when sourcing scientific optimisation tasks from real records (lane C).
---

# Lane C: optimisation tasks from real records

## Map

All four lanes produce scientific optimisation tasks. The lane identifies the source.

Use a documented model, meaningful constraints and a measured objective under an explicit budget. Choose the required artifact to fit the problem. For reusable methods, grade on held-out instances. The reference and an independent alternative must pass; the strongest cheap baseline must fail.

Record the scientific seed: original paper, dataset, benchmark family or upstream issue, plus its underlying problem. Check this identity across lanes. Related sources describing the same problem share a seed. New random seeds, sizes and parameter settings are variants. Similar task types from independent scientific sources are allowed.

**Source.** Real experimental or operational records. Scheduling is eligible when the constraints and objective carry the scientific problem.

Start with **Record mining**, then **Source audit**, **Control roles** and **Gate and calibration**.

## What fails

### The ten steps, with commands

| # | Do | Command | Green when | If it fails |
|---|---|---|---|---|
| 1 | Decide whether the source can carry a task | the three questions in `Record mining` | you can answer all three in one sentence each | change source, do not force it |
| 2 | Pick the source | checklist in `references/sources.md` | real records, ≤50 MB, recomputable objective, 3+ honest variants | change source |
| 3 | Audit the source | `Source audit`, and the record checks under it | the totals reconcile and the binding constraint actually binds | treat it as absent |
| 4 | Fix the shape | write the `why_not_textbook` paragraph into `authoring/provenance/provenance.json` | three sentences plus the decode notes | do not build the package |
| 5 | Create the package | `python handoff/algo/stages/c/_shared/pipeline.py scaffold <name>` | the tree matches a package that already passed | copy `litho-fab-nine-tools` instead |
| 6 | Write decoder and four roles | the order in `Package`, under build order | each one prints a number | see build order |
| 7 | Fix the anchors | `python <pkg>/authoring/provenance/build_instances.py` | prints `trivial < reference`, bar in between | the decoder or the reference is wrong |
| 8 | Pass the five gates | `powershell -NoProfile -ExecutionPolicy Bypass -File skills\cf-ideation-record\verify.ps1 <task>` | five columns `ok`, last line `0 not ready`, exit 0 | table in Local gates |
| 9 | Run the local review mirror | `python tools/tb200b/local_review.py handoff/algo/stages/c/<task> --slot <short-name>` | no `fail` except a shape criterion you decided to accept | text failures: fix them (`Local review`) |
| 10 | Submit, then read the receipt | `python tools/tb200b/send.py handoff/algo/stages/c algo-c-b<N> <task>` | 39 criteria with P0 = 0 and P1 ≤ 2 | read the `explanation`, not the `outcome` (`Submit, receipt, ledger`) |

Use a label (`algo-c-b<N>`) that has never been used before. The remote folder is
`<label>-<date>`, and the label is the only thing that keeps two runs apart.

## Record mining

`references/sources.md` holds the ledger: what we used, what is verified and not built yet, and
what is dead. Read it before searching, so you do not re-test a rejected source.

A record deserves a task only if the record itself can carry one. Three questions, one sentence
each:

1. **What does the agent decide?** ("which job runs on which machine, in what order"). If you
   cannot say it in one sentence, the task is not formed yet.
2. **Which coupling belongs to this operation and is absent from the textbook version?** A shared
   transport resource, a two-layer stack that blocks itself, a deep aisle where the same SKU must
   be adjacent. Without one, the review fails `novel` and `difficult`.
3. **How does the grader compute the number?** One deterministic function of the delivered plan and
   the data. No clock, no network, no model, ties broken in a documented order.

Measured on this lane: VRPTW on real Amazon routes failed `novel`/`difficult`/`agentic`; a
trace-replay task failed them as "a small precedence heuristic"; fab scheduling with reticle and pod
transport passed all 39. The same fab problem with its decode **hidden** behind a compiled
dispatcher failed five: the reviewer called it "generic black-box combinatorial optimisation: read
JSON, implement a decoder, run a local search - a competent generalist needs no photolithography
knowledge". Hiding the rules does not buy `agentic`; it strips the domain content that earns
`scientifically_grounded`. **The review judges the problem class, not whether the data is real.**

A source that honestly supports **three** instance families is enough. Do not manufacture a fourth
by twiddling constants. The test for distinctness: *a variant counts only if the feasible set
changes for a reason a plant would recognise* - a different month, a different fleet, a different
site. If only a scalar moved (a lead time, a penalty, a scenario draw), it is the same variant, and
the reviewer will say so.

**Nothing is measured until it is measured.** Download the bytes and count rows and keys before a
decoder exists. Then run the kill test below: it decides whether this record is worth a build at
all, and a flat record dies here in an hour instead of after a build.

### The kill test: is there room above a greedy?

This is the step that decides whether the source is worth a build, and it has a definition,
because "greedy versus search" is otherwise unfalsifiable.

* Compare a one-pass rule, one improvement step, a short iterative hill climb, and an appropriate stock solver under recorded budgets. A weak no-search baseline is not enough.
* Run the reference and a structurally independent alternative through the actual grader. Repeat stochastic methods across at least three prespecified seeds; retain failures.
* Reject the current task shape when a cheap method passes. Do not raise the gate merely to rescue it. A 30% objective gap is not a universal scientific requirement.
* Test whether the claimed scientific constraint matters: relax/remove it and measure feasibility and objective changes. Report slack in physical units. Low average utilisation does not prove the optimum is trivial; 90% utilisation is not a universal admission rule.

**Legacy restart probe.** Use restart_probe.py ratios only as diagnostics for the existing cost-plus-cap template. Keep every passing shortcut and its evidence in authoring records. If it defeats the intended difficulty, mark the shape HOLD and redesign or stop. Do not hide successful controls to improve a review, and do not replace held-out instances based on their measured outcomes.

**Cost + cap shape: measure four numbers, then decide.**
1. `cap` = the makespan of the plan the record ran, i.e. one-pass dispatch in record order. It is
   public: it goes in `instances.json` and in the instruction.
2. `trivial` = that plan's cost. `extreme` = the plan that minimises the cost with the cap ignored -
   every unit of work on one resource.
3. `reference` = the best plan you can build under the cap; `bar = reference + alpha * (trivial -
   reference)`, with `alpha` from the probe steps above.
4. Two rejections, both before any documentation. `makespan(extreme) <= cap`: one line answers the
   task, so drop the pair, or tighten the cap to `0.95 * makespan(extreme)` and rebuild `reference`.
   `cost(plan that minimises the old objective) <= bar`: the two directions do not conflict, drop it.
5. Both pass: build. The cap is published, the bar stays hidden.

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

### Opening the record

A record arrives as a file, not as a statement, so the parse itself is part of the audit.
One record passed a first read while being undecodable from its headers: the column named `Q` was a label and the column named `item_WEEK` held the
quantity. Nothing below is optional.

When a record is killed, audit it anyway - bytes, checksum, licence, the number that killed it -
in `references/sources.md`, and keep the audit script under `_dropped-<name>/`, so the next hunt
does not repeat it.

1. **Open it with the right parser.** Archives, `.xlsx`, `.sqlite`, `.accdb`, space-separated CSVs
   all arrive on this lane. For Access the ODBC driver bitness must match the Python bitness; when
   it does not, the error reads "data source name not found", not "wrong architecture". Try in
   order: native library, ODBC, LibreOffice conversion, pure-python parser - and record which one
   worked.
2. **Profile every table**, not just the first: rows, columns, the first rows of each, and what
   each column means *as the data forces it*. The third mining question cannot be answered without
   this.
3. **Reconcile totals and keys across tables.** Sum production, sum demand, initial stock and final
   stock must close; every foreign key must resolve to a row. One inconsistent total is enough to
   reject a decode, and a header alone will not tell you. If the record ships numbers rounded to
   two decimals, compare with a tolerance of half the last stored digit, not exactly.
4. **Look for silent corruption.** Numbers stored as the string `"NaN"`, columns that should
   co-refer but do not, sentinel values that look like data.

Beyond the four shared fields, a record package also fills `shape`, `what_we_changed`,
`why_not_textbook`, `truth` and `determinism` in `provenance.json` - every field, not just the ones
you enjoy.

When the source is a bare dataset with no paper there is no rule text to cite, and `conventions`
then means the consistency check that forces the reading, with its result ("taking column 6 closes
the stock balance in 11,004 of 11,004 cells; column 5 leaves 2,689 negative"). If a rule cannot be
sourced, computed or declared, the decode is a guess and the anchors are meaningless.

## Package

```powershell
python handoff/algo/stages/c/_shared/pipeline.py scaffold <name>
```

It copies the skeleton from `litho-fab-scheduling` and rewrites three things that otherwise cost a
review slot each: `task.toml`'s `name`, the tool name inside the shipped `tests/grade.py`
(`"tool": {"name": ...}` — no gate looks for it), and the `README.md` / `instruction.md` lines in
`environment/.dockerignore`, where a bare `README.md` can shadow the `environment/app/README.md`
that the Dockerfile copies into the image.

If you copy a package by hand instead, check all three yourself. A stale `task.toml` name is a
`stale-slug` finding.

**A clone carries the old instance count into files the agent reads.** The multi-instance README, the
starter's docstring, the builder's prose and `task.toml` keywords all name the machine or instance
count, and a generator that patches only the data ships a contract that contradicts the verifier: the
reviewer files it as a `well_specified` P0, not a typo. After generating, grep the agent-visible tree
for the old number and fail the build on a hit; the data files are the only place it may appear.

**One edit you must make:** the skeleton's `authoring/provenance/build_instances.py` still writes the
pre-2026-12-09 bar (`trivial + alpha * (reference - trivial)`). Change that line to
`reference + alpha * (trivial - reference)` and put `formula_direction: "reference_anchored"` in
`gate.json` - otherwise the package ships the loose direction while this skill claims the strict one,
and `gate_audit.py` will say so.

The layout is `instruction.md`, `README.md`, `task.toml`, `environment/`, `solution/`,
`tests/`, `authoring/`.

**Build order.** Do not write five files at once. After each one, run `build_instances.py` and look at the
number it prints; if it cannot print a number, stop and fix that file.

1. **Decoder** — `score_one(instance, plan) -> float` in `tests/grade.py`. First make the
   trivial plan (jobs taken in file order) return a number. Nothing downstream works until
   this does.
2. **Reference** — `solution/<entry>.py`. A construction (a few priority rules, keep the best)
   plus one cheap improvement step (move one job to its best position). It must come out
   strictly better than trivial.
3. **Naive** — keep only the laziest legal rule of the construction. It must score reward 0 and
   fail the actual pass rule; report objective gap and runtime.
4. **Defective** — take the reference and **delete the mechanism**: the reticle and pod
   transport, the blocking rule, the setup times. It must exceed the bar on *every* instance.
   If it passes anywhere, the bar is not testing the mechanism; go back to step 7.
5. **Alternative** — a different construction and a different neighbourhood (not the same
   heuristic with other constants). It must clear every bar. If it cannot, the bar is too tight.

Then read the numbers you just produced, because they answer a question the gates cannot:

* **Does the alternative match or beat the reference?** If it does, one of two things is true:
  your reference is weak, or the instances are flat. Either way the review will fail
  `difficult`. Probe it: run a short stochastic search (simulated annealing or iterated local
  search, a few minutes per instance) from the current best plan. If it gains at least 5 %, the
  reference is weak — use that solver as the reference and the bar tightens with it. If it gains
  under 2 %, the instances are flat and **the package cannot pass**; drop it before spending a
  slot instead of rewording the documents.
* **Is the objective mostly fixed overhead?** Split the reference objective into a part that
  every plan pays whatever it does ("a crane move costs 1.2764 kWh") and a part the plan can
  choose. If the fixed part is 90 % of the number, count the minimum number of jobs: if the
  reference already sits at that minimum on most instances, the decision space is forced and no
  solver will separate. Drop the source.

Only when all five print numbers, and that check is settled, do you write the instruction and
the README.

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

1. Read `tests/truth.json` into memory, then deny the child access without deleting it; repeated verification must still work.
2. Run the submission in a child process, which receives only view copies of the instances.
3. In the production Linux verifier, use supported subprocess identity arguments (user, group, extra_groups) with explicit permissions, or an isolated service/container. Fail closed when isolation is unavailable; same-user Windows runs are not security validation.
4. Create the output directory root-only, mode 0700, before the child starts.
5. Send the child's stderr to a file, never a pipe, and wrap `killpg` in `try/except OSError`.
6. Recompute the objective and the reward in the parent from the verifier's own copy of the data.

## Control roles

The four routes are the same on every lane: reference (1), alternative (1, written from the
instruction **before** the grader is opened, otherwise it is not independent evidence), naive (0),
empty (0).

On this lane the naive route is unusually strong, because it is what the plant actually did. The bar
has to beat the real dispatch, not a strawman - which is why the record's own practice is the naive
route and the reference has to be measured against it.

## Gate and calibration

**Freeze the evaluation design before measuring it.** For a generated hidden family, save the generator version, sampling rule and holdout manifest before running solvers. Report every sampled instance, including failures; never retain only seeds where the reference and alternative pass. Repeated runs on the same fixtures test repeatability, not generalisation. Compare stock solvers, short local search or restarts, and cheap model fitting at the same declared budget. A weak named baseline is not evidence that all cheap methods fail.

`bar = reference + alpha * (trivial - reference)`, per instance, never below the reference (the
reference must pass it) and never taken from a published result; `alpha = 0.4` by default, and the
probe steps in Record mining decide whether that alpha is small enough.
`authoring/evidence/gate.json` keeps `trivial`, `reference`, `bar` and the
ratio `bar/reference`, which must stay ≤ 1.9.

**The anchor window, and why it kills sources.** These requirements are not independent — and
note that the laziness gate is measured on the **naive role**, which need not be the same plan as
the trivial anchor (in the fab packages the shipped starter is 4.5× the reference while the anchor
is 1.14×, so the two numbers are not interchangeable):

* the laziness gate wants `naive / reference ≥ 1.25`;
* the shipped starter must sit *above* the bar, or the starter already passes;
* the tightness gate wants `bar / reference ≤ 1.9`, and `bar/r = 0.6 + 0.4·(t/r)`, so `t/r ≤ 3.25`;
* the discrimination gate wants the defective plan over the bar by 1.05×, so
  `t/r < ((d/r) / 1.05 − 0.6) / 0.4`, where `d/r` is how well your mechanism-blind solver scores.

The two upper bounds are the ones that kill sources. With a defective at 1.29× the reference the
anchor cannot exceed 1.57× the reference; a plan tuned down into that window is the "trivial anchor
taken from a deliberately bad plan" trap. So **before building, compute `t/r` for the obvious
one-pass plan on your instances.** If it sits above about 3.25 — or above about 1.57 when your
mechanism-blind solver is strong — the source cannot be packaged honestly: stop.

## Instruction and docs

State the decision and the objective; never state the method. The instruction carries the objective
function, the constraints, the delivery format and the bar; the README carries `Difficulty`,
`Reference solution`, `Verification` and `Provenance`, with every number rendered from `gate.json`
rather than typed.

## Local gates

```
package                  static  gate/ref  naive   ctrl   disc   note
litho-fab-nine-tools     ok      1.20      389%    1100   ok     ...
```

| column | meaning | what to change when it is wrong |
|---|---|---|
| `static` | preflight, operator guards, visibility, and every Dockerfile `COPY` source exists | fix what the report names; a missing `COPY` source burns two hours of image build per run |
| `gate/ref` | `bar/reference`, must be ≤ 1.9 | the bar is too loose: make the trivial anchor stronger or the reference better |
| `naive` | the strongest cheap control must fail the actual pass rule | passing means the intended difficulty is not established |
| `ctrl` | the four role rewards, must read `1100` | the reference or the alternative missed a bar: fix the plan, not the bar |
| `disc` | the defective plan must exceed the bar on every instance, by at least 1.05x | it passed somewhere: the bar is not testing the mechanism |

## Local review

The five gates prove the package *works*. They never read a sentence, so they cannot tell you
whether the review will accept it. Our own host runs the same 39 criteria through a Docker
review in about 40 minutes, and it costs no platform slot:

```powershell
python tools/tb200b/local_review.py handoff/algo/stages/c/<task> --slot <short-name>
```

Read it exactly like a platform receipt (Submit). Two outcomes matter:

* A text failure — `well_specified`, `typos`, `instruction_clarity`, `reviewable`,
  `test_instruction_alignment` — is a real bug. It will fail on the platform the same way, so
  fix it now, while it is free.
* A `difficult` failure is a design signal, not a wording problem: the reviewer is saying a
  simple greedy clears your bars. Go back to the alternative-vs-reference check under build order.

Budget it honestly: the mirror costs 40 minutes, a platform slot costs 3.5 to 7 hours and is
gone once spent. Do not submit a package that has not been through the mirror.

## Submit, receipt, ledger

```powershell
python tools/tb200b/cf_lane_b.py results <run> --output json
python tools/tb200b/cf_lane_b.py artifacts <run> --output json     # find check_report.json
python tools/tb200b/cf_lane_b.py artifact <run> <path> --output verdict.json
```

The verdicts live in `rubrics/cosmosforge-rubrics/check_report.json`, at
`results[0].checks.<criterion>`: `outcome` is `pass`/`fail`, `explanation` is the human reason.
Work from the explanation, and map each one to a fix in `references/rubric-outcomes.md`.

**Three criteria cannot be fixed by rewriting:** `novel`, `difficult`, `agentic`. When one of
them fails, change the problem class; do not reword the instruction.

## Batch loop

A batch is always the same loop: pick N unused sources, measure the anchors, build, pass the four
gates, submit under one label, poll the receipts, record, seal. Only the driver differs.

- **On this lane:** `send.py` + `week.py` + `archive_lane.py` (D drives `pipe_d.py`).
- **This lane's numbers:** one Amazon route is ~150-250 stops; keep a task under ~2,000 stops.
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

| Trap | Cost |
|---|---|
| an objective that is mostly fixed overhead (a fixed cost per crane move made up 90.6–92.3 % of a 22.38 kWh plan) | the space is nearly forced: the reference was already at the move-count floor on 3 of 4 instances and a 150 s search gained 0.00 / 5.05 / 0.00 / 0.59 %, so `difficult` cannot pass |
| hiding the rules to buy `agentic` (a compiled dispatcher with no source) | the reviewer reads it as "generic black-box combinatorial optimisation" and fails `scientifically_grounded` and `difficult`; the same problem with the rules documented scored 39/39 |
| the delivered file imports something the verifier does not ship | a solver that calls it works in development and fails at grading: `well_specified`, and the oracle may not even run |
| a source whose hard constraint never binds (113 free lanes of 700 at every period) | every objective it can express is attained by a one-line greedy, so `difficult` cannot pass; the kill test in `Source audit` kills it in an hour |
| a header that lies (the column named `Q` was a label, `item_WEEK` held the quantity) | a decoder written to the header compiles and is silently wrong; reconcile totals instead |
| a Dockerfile `COPY` of a file that does not exist | two image builds of 1.5–2.2 h each, run wasted (gate 1 now checks it) |
| machine count in the text disagreeing with the data | one run: `well_specified` P0 + `typos` + `instruction_clarity` |
| README quoting control numbers from an older engine | one run: `reviewable` + both explanation criteria |
| hand-written anchors instead of generated ones | one run, five criteria |
| `task.toml` `name` not matching the directory | `stale-slug`, one slot wasted |
| child stderr on a pipe | the timeout branch raises `PermissionError` and no reward is written |
| a rule stated in the instruction that the grader does not implement | `test_instruction_alignment`: an unenforced rule is a false promise |
| the trivial anchor taken from a deliberately bad plan | the bar lands at 3x the reference and 0.4 cannot save it |
| a flat objective | a strong cheap method passes; measure rather than impose a universal percentage |
| picking instances by stop count or window width | they either clear the bar by distance alone or no independent plan can |
| a second package from the same data with other constants | padding; the reviewer asks what is different |

## Checklist

Six mechanical checks, not four (see `handoff/algo/prompts/COMMON.md`, Mill): the reference runs twice and must agree with itself, the no-op/empty submission fails, **every trap fails**, every alternative passes, the naive route fails the declared pass rule, and the `gate.json` formula matches `instances[].gate`. If a natural baseline clears the gate, discard the task - do not raise alpha.

- [ ] Sealed right after the receipt: `python tools/tb200b/archive_lane.py seal <pkg> --run <run-id> --p0 <n> --p1 <n>`, then `check` reports no drift. A repair needs a new run id and a new seal; `build` only bundles ready/reviewed packages.

Four of the last four reviews on this lane failed on "the document contradicts the data", and
each time three to six criteria fell together (`well_specified` P0, `typos`,
`instruction_clarity`, `test_instruction_alignment`, `reviewable`, and the two explanation
criteria). Check each line against the data, not against your memory:

| Check | How | What breaks when it is wrong |
|---|---|---|
| instance, machine and job counts | `len()` them in `instances.json` | the text says six machines, the data has three: `well_specified` P0 |
| the path of each documented field | print `instance.keys()` and walk down | `weights.horizon` documented as `settings.horizon`: `typos` |
| min and max of every quoted range | `min()`/`max()` in the data | "1 to 325 s" when the data stops at 244 |
| whether ids are dense and zero-based | print the id list | "not dense, not zero-based" when the data is 0..291 |
| anchors, bar, naive gap, role means | `authoring/evidence/gate.json` and `controls.json` | numbers copied from an older engine: `reviewable` plus both explanation criteria |
| the number of rows in the role table | that paragraph of the README | "five roles" above a four-row table |

Only two sources of numbers are allowed: `gate.json` / `controls.json`, or a value you compute
from the data in front of you. Anything recalled is wrong. State one fact in one place; the same
count written in four files is three chances to miss an edit.

### The instruction states rules, never hints

A reviewer reads the instruction as a contract and will strip anything that teaches the answer.
Four things have failed on this lane:

* **Describing the shipped anchor step by step**, including its tie-breaks. That is the anchor's
  definition, not the contract: it belongs in the README, under the reference-solution section.
* **Hinting at the mechanism** — "a coil put in an upper place above a coil still to be fetched
  costs two extra moves" is the answer to the puzzle.
* **Narrating data statistics** the solver can read off `instances.json`: counts, ranges,
  distributions. State the schema, not the summary.
* **A legality rule the grader does not implement.** An unenforced rule is a false promise and
  fails `test_instruction_alignment`; worse, if your own reference breaks the rule, it also
  fails `well_specified`. Before submitting, walk each legality bullet and point at the line of
  `tests/grade.py` that enforces it. If there is no such line, delete the bullet or write the
  check.

## References

- Current shared author contract (bundled): [author-contract.md](references/author-contract.md). Read this before using historical template examples.

- `references/rubric-outcomes.md` — the 17 criteria that have actually failed on this lane, how
  each one failed, and the fix.
- `references/sources.md` — the source ledger and the five-question checklist.
- `verify.ps1` / `verify.sh` — one command, five gates. Windows needs `-ExecutionPolicy Bypass`.
  Exit code 0 is the only permission to submit.
