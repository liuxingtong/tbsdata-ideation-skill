---
name: cf-ideation-record
description: Build a CosmosForge/TB200 optimisation task whose instances are real recorded data. A nine-step runbook — every step has the command, the pass test, and what to change when it fails.
---

# Lane C: optimisation tasks from real records

The task shape you are building: the agent gets a folder of real recorded data, delivers one
`.py` file, and is scored on the objective value of the plan it produces, against a hidden
per-instance bar.

**Use this** when the data is a real record (a plant's published benchmark, a recorded trace,
an operational dataset), the decision is one well-defined optimisation, and a deterministic
script can recompute the objective.

**Do not use this** when the task needs the network, a GPU or a model at scoring time, when
there is a single known answer to compare against, or when the work is analysis rather than a
decision.

## The nine steps

| # | Do | Command | Green when | If it fails |
|---|---|---|---|---|
| 1 | Decide whether the source can carry a task | the three questions in §1 | you can answer all three in one sentence each | change source, do not force it |
| 2 | Pick the source | checklist in `references/sources.md` | real records, ≤50 MB, recomputable objective, enough for 4+ variants | change source |
| 3 | Verify the source | download it, unzip, count rows | you have seen the header and the row count yourself | treat it as absent |
| 4 | Fix the shape | write `authoring/NOTES.md` (§4) | three sentences plus the decode notes | do not build the package |
| 5 | Create the package | `python handoff/algo/stages/c/_shared/pipeline.py scaffold <name>` | the tree matches a package that already passed | copy `litho-fab-nine-tools` instead |
| 6 | Write decoder and four roles | the order in §6 | each one prints a number | see §6 |
| 7 | Fix the anchors | `python <pkg>/authoring/provenance/build_instances.py` | prints `trivial < reference`, bar in between | the decoder or the reference is wrong |
| 8 | Pass the five gates | `powershell -NoProfile -ExecutionPolicy Bypass -File skills\cf-ideation-record\verify.ps1 <task>` | five columns `ok`, last line `0 not ready`, exit 0 | table in §8 |
| 9 | Run the local review mirror | `python tools/tb200b/local_review.py handoff/algo/stages/c/<task> --slot <short-name>` | no `fail` except a shape criterion you decided to accept | text failures: fix them (§9) |
| 10 | Submit, then read the receipt | `python tools/tb200b/send.py handoff/algo/stages/c algo-c-b<N> <task>` | 39 criteria with P0 = 0 and P1 ≤ 2 | read the `explanation`, not the `outcome` (§10) |

Use a label (`algo-c-b<N>`) that has never been used before. The remote folder is
`<label>-<date>`, and the label is the only thing that keeps two runs apart.

## 1. Three questions

1. **What does the agent decide?** One sentence ("which job runs on which machine, in what
   order"). If you cannot say it in one sentence, the task is not formed yet.
2. **Which coupling belongs to this operation and is absent from the textbook version?** A
   shared transport resource, a two-layer stack that blocks itself, a deep aisle where the same
   SKU must be adjacent. Without one, the review fails `novel` and `difficult`.
3. **How does the grader compute the number?** One deterministic function of the delivered
   plan and the data. No clock, no network, no model, ties broken in a documented order.

Measured on this lane: VRPTW on real Amazon routes failed `novel`/`difficult`/`agentic`; a
trace-replay task failed them as "a small precedence heuristic"; fab scheduling with reticle
and pod transport passed all 39, and crane scheduling in a real steel coil yard passes the
same local gates. **The review judges the problem class, not whether the data is real.**

## 2. Sources

`references/sources.md` holds the ledger: what we used, what is verified and not built yet,
and what is dead. Read it before searching, so you do not re-test a rejected source.

## 3. Verify, do not trust

Download the data, unzip it, print the header and the row count. A source that "should" contain
the matrix usually does not. Check the licence string at the same time — it has to survive into
`authoring/provenance/provenance.json`.

## 4. The shape note

`authoring/NOTES.md` answers the three questions above, then records:

* the page or section each decode rule comes from, with the page number;
* every convention you had to invent because the publication leaves it open, and the sentence
  "this is ours, not the authors'";
* which published scenarios you measured and dropped, and the number that killed them.

If a rule cannot be sourced or declared, the decode is a guess and the anchors are meaningless.

## 5. Create the package

```powershell
python handoff/algo/stages/c/_shared/pipeline.py scaffold <name>
```

It copies the skeleton from `litho-fab-scheduling` and rewrites `task.toml` so that
`name = "terminal-bench-science/<name>"`. If you copy a package by hand instead, change that
line yourself — a stale name is a `stale-slug` finding and one wasted review slot.

The layout is `instruction.md`, `README.md`, `task.toml`, `environment/`, `solution/`,
`tests/`, `authoring/`.

## 6. Build order: decoder, then four roles

Do not write five files at once. After each one, run `build_instances.py` and look at the
number it prints; if it cannot print a number, stop and fix that file.

1. **Decoder** — `score_one(instance, plan) -> float` in `tests/grade.py`. First make the
   trivial plan (jobs taken in file order) return a number. Nothing downstream works until
   this does.
2. **Reference** — `solution/<entry>.py`. A construction (a few priority rules, keep the best)
   plus one cheap improvement step (move one job to its best position). It must come out
   strictly better than trivial.
3. **Naive** — keep only the laziest legal rule of the construction. It must score reward 0 and
   be at least 25 % worse than the reference.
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

Only when all five print numbers, and that check is settled, do you write the instruction and
the README.

## 7. Anchors

`bar = trivial + 0.4 * (reference - trivial)`, per instance, never above the reference and never
taken from a published result. `authoring/evidence/gate.json` keeps `trivial`, `reference`, `bar`
and the ratio `bar/reference`, which must stay ≤ 1.9.

## 8. The five gates

```
package                  static  gate/ref  naive   ctrl   disc   note
litho-fab-nine-tools     ok      1.20      389%    1100   ok     ...
```

| column | meaning | what to change when it is wrong |
|---|---|---|
| `static` | preflight, operator guards, visibility, and every Dockerfile `COPY` source exists | fix what the report names; a missing `COPY` source burns two hours of image build per run |
| `gate/ref` | `bar/reference`, must be ≤ 1.9 | the bar is too loose: make the trivial anchor stronger or the reference better |
| `naive` | how much worse the laziest plan is, must be ≥ 25 % | too small: naive is too strong, or the reference is too weak |
| `ctrl` | the four role rewards, must read `1100` | the reference or the alternative missed a bar: fix the plan, not the bar |
| `disc` | the defective plan must exceed the bar on every instance, by at least 1.05x | it passed somewhere: the bar is not testing the mechanism |

## 9. The local review mirror

The five gates prove the package *works*. They never read a sentence, so they cannot tell you
whether the review will accept it. Our own host runs the same 39 criteria through a Docker
review in about 40 minutes, and it costs no platform slot:

```powershell
python tools/tb200b/local_review.py handoff/algo/stages/c/<task> --slot <short-name>
```

Read it exactly like a platform receipt (§10). Two outcomes matter:

* A text failure — `well_specified`, `typos`, `instruction_clarity`, `reviewable`,
  `test_instruction_alignment` — is a real bug. It will fail on the platform the same way, so
  fix it now, while it is free.
* A `difficult` failure is a design signal, not a wording problem: the reviewer is saying a
  simple greedy clears your bars. Go back to the alternative-vs-reference check in §6.

Budget it honestly: the mirror costs 40 minutes, a platform slot costs 3.5 to 7 hours and is
gone once spent. Do not submit a package that has not been through the mirror.

## 10. Submit and read the receipt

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

## Before you submit: check the numbers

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

## The grader must do these six things

1. Read `tests/truth.json` into memory, then `unlink` it (or `chmod 000`) before submitted code
   runs.
2. Run the submission in a child process, which receives only view copies of the instances.
3. On POSIX, drop the child to uid 65534 through `preexec_fn`.
4. Create the output directory root-only, mode 0700, before the child starts.
5. Send the child's stderr to a file, never a pipe, and wrap `killpg` in `try/except OSError`.
6. Recompute the objective and the reward in the parent from the verifier's own copy of the data.

## Traps we paid for

| Trap | Cost |
|---|---|
| a Dockerfile `COPY` of a file that does not exist | two image builds of 1.5–2.2 h each, run wasted (gate 1 now checks it) |
| machine count in the text disagreeing with the data | one run: `well_specified` P0 + `typos` + `instruction_clarity` |
| README quoting control numbers from an older engine | one run: `reviewable` + both explanation criteria |
| hand-written anchors instead of generated ones | one run, five criteria |
| `task.toml` `name` not matching the directory | `stale-slug`, one slot wasted |
| child stderr on a pipe | the timeout branch raises `PermissionError` and no reward is written |
| a rule stated in the instruction that the grader does not implement | `test_instruction_alignment`: an unenforced rule is a false promise |
| the trivial anchor taken from a deliberately bad plan | the bar lands at 3x the reference and 0.4 cannot save it |
| a flat objective | no 25 % gap exists (sum of completion times on factory data is like this) |
| picking instances by stop count or window width | they either clear the bar by distance alone or no independent plan can |
| a second package from the same data with other constants | padding; the reviewer asks what is different |

## Files

- `references/rubric-outcomes.md` — the 17 criteria that have actually failed on this lane, how
  each one failed, and the fix.
- `references/sources.md` — the source ledger and the five-question checklist.
- `verify.ps1` / `verify.sh` — one command, five gates. Windows needs `-ExecutionPolicy Bypass`.
  Exit code 0 is the only permission to submit.
