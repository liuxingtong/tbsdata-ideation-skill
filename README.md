---
name: skills
description: Use when adding or editing a lane skill. The thirteen sections every lane skill shares, the extras each lane adds in line, and the rules that keep the four from drifting apart again.
---

# The lane skills

Four lanes, four skills, one flat shape. This is the referee note; `tools/tb200b/skill_lint.py`
is the referee.

| Lane | Skill | Job |
|---|---|---|
| B | `cf-ideation-opt` | a paper-defined optimisation problem |
| C | `cf-ideation-record` | instances that are real recorded data |
| D | `cf-ideation-bench` | an open benchmark with no proven optimum |
| E | `cf-ideation-issue` | a real defect, located and repaired |

No lane A skill: the lane is parked, evidence in `handoff/algo/PLAN-200-ABCD.md` 2.2.

## The thirteen shared sections

In this order, in every skill:

| # | Section | What it answers |
|---:|---|---|
| 1 | `Map` | which section handles which stage |
| 2 | `What fails` | how a task on this lane dies |
| 3 | `Source` | where the task comes from |
| 4 | `Source audit` | is that source trustworthy, verifiable, recomputable |
| 5 | `Package` | the package contract |
| 6 | `Starter isolation` | what ships must not contain the answer |
| 7 | `Grader and isolation` | how the number is computed and what the submission cannot touch |
| 8 | `Gate and calibration` | the threshold and its two anchors |
| 9 | `Local gates` | the four static checks before a review slot is spent |
| 10 | `Submit, receipt, ledger` | submit, read the verdict, record it |
| 11 | `Pitfalls` | failures already paid for |
| 12 | `Checklist` | the last pass before submitting |
| 13 | `References` | the files to open next |

Extras sit **in line**, at the point of the pipeline where they happen - no appendix, no separate
bucket: C adds `The record catalogue`, `Shape note`, `Build order`, `Local review`; D adds
`Control roles`, `Instruction and docs`, `Local review`, `Batch loop`, `Receipt failures`,
`Scale and ceilings`, `What this skill cannot promise`; E adds `Scaffold`,
`Four ways to get the defect`; B adds `Control roles`, `Instruction and docs`.

Counts: B 15, C 17, D 20, E 16. The differences are real work, not formatting.

## What the linter enforces

R1 one skill per expected lane · R2 front-matter whose description starts with "Use when" ·
R3 English only · R4 one H1 naming the lane · R5 a pitfalls section and a checklist section ·
R6 last section is `References` · R7 at most 900 lines · R8 `Map` is the first section ·
R9 the last three are `Pitfalls`, `Checklist`, `References` in that order ·
R10 `Source` before `Package` · R11 no `Lane specifics:` prefix (the annex device is retired).

```powershell
python tools/tb200b/skill_lint.py --strict
```
