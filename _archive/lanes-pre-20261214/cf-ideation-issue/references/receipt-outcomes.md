# Rubric verdicts seen so far, and what to do about them

Source: 14 complete receipts recorded in `handoff/sysdebug/ledger.json` (2026-12-08 to 2026-12-09).
Every package passed `format`, `oracle-nop` and `ngrams`; all failures are `rubrics`.

Summary: `scientifically_grounded` is a genre verdict and cannot be fixed in the docs — lane E treats it as
out of scope. `anti_cheat_robustness`, `verifiable`, `deterministic_reproducible`, `well_specified` and
`essential_difficulty` have all been fixed in practice. `difficult`, `agentic` and `novel` mean the task is
too small or too close to a known problem class.

## Receipts

| Run | Task | P0 | Main issue |
|---|---|---|---|
| `run-43900a7e0c6c` | E-01 | 2 | scientific; `anti_cheat` (the stub wrote `obs.json` and exited) |
| `run-43900a7e0c6c` | E-05 | 4 | also `well_specified` (overlapping triggers) and `essential_difficulty` (an iteration cap passed) |
| `run-21f6fe8dec9e` | E-21 | 1 | scientific only |
| `run-7acfed95ef19` | E-22 | 4 | also `solvable` (Dockerfile copied a file that did not exist) |
| `run-3b47f79d1bca` | E-05 | 2 | `well_specified`, scientific |
| `run-34b536668e5f` | E-01 | 1 | `anti_cheat` cleared, scientific only |
| `run-c0e7e66db67e` | E-23 | 4 | `verifiable` + `deterministic_reproducible` (truth deleted), `anti_cheat` (graded on instance A) |
| `run-084da3833902` | E-24 | 2 | scientific, `anti_cheat` |
| `run-70a80acf34c7` | E-26 | 2 | scientific, `essential_difficulty` |
| `run-8c269b1de0a6` | E-27 | 3 | `well_specified`, `anti_cheat`, `essential_difficulty` (a cubic fit also passed) |
| `run-dc35419c50ad` | E-28 | 2 | `well_specified` (wrong unit word, claim about held-out pressures, overlapping invariants) |
| `run-fecb47fff801` | E-29 | 3 | `well_specified`, scientific, `anti_cheat` |
| `run-a0ae3d172175` | E-30 | 3 | `well_specified`, scientific, `essential_difficulty` |
| `run-cec8f2140c39` | E-05 | 2 | scientific, `essential_difficulty` (the cap still passed) |

## Fixable

| Verdict | What the reviewer saw | Fix |
|---|---|---|
| `anti_cheat_robustness` | a stub wrote the observations and exited; instance A answers hard-coded | parent-driven calls, or grade on instance B plus a `static` control route |
| `verifiable`, `deterministic_reproducible` | truth deleted, second run failed | `chmod 000`; fixed CTRF timestamp |
| `well_specified` | overlapping trigger words; relative paths; statements that contradict the data | mutually exclusive vocabulary, one factual sentence, absolute paths |
| `essential_difficulty` | an iteration cap, a cubic fit, or a one-row shift passed | make the shortcut miss the tolerance: narrow standards, slower convergence, extreme points |
| `solvable` | Dockerfile copied a missing file | the hygiene gate now checks every COPY source |
| `task_readme`, `reviewable`, `*_explanation_quality` | hand-written numbers, counts that disagree with the truth | generate every number from the data |

## Not fixable here

| Verdict | Reviewer's point | Action |
|---|---|---|
| `scientifically_grounded` | "generic software incident diagnosis, not a research workflow" | only a measurement pipeline with held-out prediction and a tolerance passes; lane E waives it |
| `difficult`, `agentic` | the task is small and a single file solves it | change the source or the shape; rewriting the docs does nothing |
| `novel` | a public benchmark or textbook problem class | lane E is structurally safe (no issue number, no upstream name); if it fires, the instruction leaked something |
