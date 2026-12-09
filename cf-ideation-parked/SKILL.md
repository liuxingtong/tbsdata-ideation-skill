---
name: cf-ideation-parked
description: Use when someone proposes shipping a public contest problem (AtCoder Heuristic Contest, Google Hash Code, IOI/ICPC output-only) as a TB200 task, or asks why lane A has no slots. Records the three measured attempts behind the 2026-12-08 decision, the verdicts verbatim, why the genre cannot be repaired, and the only two shapes that would revive the slot.
---

# Lane A: public contest tasks (closed, 2026-12-08)

## 0. The verdict in one line

Public contest problems pass every mechanical check and still fail the four genre rubrics,
because the genre itself makes them easy and famous. Lane A was parked with 0 slots.

## 1. The three measurements

| Attempt | Run | Outcome |
|---|---|---|
| A-01 two-machine coating line (our own variant of a family-scheduling shape) | `run-484d01186ed7` (platform, k8s) | format / oracle-nop / ngrams all pass; rubrics fail 8, of which 5 genre. A one-line "sort by paint family" cleared all six hidden gates (190,277 against a gate of 341,189); reproduced 6/6 locally |
| A-02 weighted tag slideshow (Hash Code 2019 re-scoped) | not submitted | four local gates green, but "greedy pairing + nearest-neighbour chain" cleared 6/6 (1,745 against a gate of 1,135); held back per the stop rule |
| AHC026 Stack of Boxes (the real contest problem) | local `run-f77b9c7f8a13` then `run-546ff0d9acc1` | failures 14 then 8; the 3 fixable ones are fixed (preflight now 0 errors, 0 warnings), 5 genre ones remain |

## 2. The verdicts, verbatim

- `novel`: a public 2023 AtCoder problem; statements, editorials, leaderboards and solution families are all public.
- `scientifically_grounded`: a synthetic contest, not a research workflow - no real observation, instrument or paper behind it.
- `difficult`: the reviewer holds that "editorial baseline plus a small random restart" is reachable in four hours.
- `agentic`: write one solver, run it once, done - no multi-step environment interaction and no debugging.

## 3. Why the genre cannot be repaired

1. A contest exists so that a solver can invent an algorithm in a couple of hours. That design goal
   makes a natural greedy near-optimal, so `difficult` cannot hold.
2. The statement, the instances and the scoring function are public and searchable, so `novel` always fires.
3. The deliverable is one solution file with nothing to explore, so `agentic` fails too.

Rewording, retuning alpha, changing the difficulty tier or deleting a leaderboard reference from the
instruction changes none of the three. Do not spend a review slot re-testing them.

## 4. What would actually revive the slot

Only two shapes, and neither is lane A any more:

- **change the instance source** to real recorded data, with the objective still ours - that is lane C;
- **add research judgement**: the deliverable becomes evidence plus a claim a reviewer can check, not a
  score - that is lane B or E.

## 5. The output-only candidates that were queued and never enabled

Luogu P4021 (CTSC2012 shortest path), P1737 (NOI2016 wild computation), P1335 (NOI2013 cultivation):
same data-delivery shape as AHC026 (ship instances, take an output file, score with the official
checker). Same risk. They are only worth trying after measuring the natural greedy against the
reference on real instances and finding that the greedy cannot clear the gate.

## 6. Checklist for a proposal that cites a contest

- [ ] The natural greedy has been measured, on the real instances, and scores 0.
- [ ] The instance source is not the contest's own downloadable set.
- [ ] The deliverable is more than "one solution file".
- [ ] `provenance.json` would still be able to name a paper or a real record, not a contest page.

If any box is unticked, the answer is no.

## 7. Pitfalls

| Symptom | Cause | Fix |
|---|---|---|
| A contest task passes mechanical checks and dies on rubrics | the genre, not the packaging | do not repair it; park it |
| "Just make the gate harder" | the gate is already at the reference; a natural greedy still clears it | no - measure the greedy first |
| A re-scoped contest problem (different objective, same instances) | the instances are the tell | change the instance source too |
| `scope` appears in the failure list | scope verdicts no longer count (2026-12-08) | ignore that line |

## 8. References

- `handoff/algo/PLAN-200-ABCD.md` section 2 (quota table) and section 2.2 (the parking decision)
- `handoff/algo/sources-a-license.md` (the AHC data licence finding, kept for the record)
- `handoff/algo/ledger-a.json` (both runs, both verdicts)
