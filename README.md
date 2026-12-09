---
name: skills
description: Use when adding or editing a lane skill. The skeleton every lane skill shares, which stages each lane actually has, and the rule that keeps the vocabulary from drifting again.
---

# The lane skills

Four lanes, four skills, one vocabulary. This file is the referee note; `tools/tb200b/skill_lint.py`
is the referee.

| Lane | Skill | Job |
|---|---|---|
| B | `cf-ideation-opt` | a paper-defined optimisation problem |
| C | `cf-ideation-record` | instances that are real recorded data |
| D | `cf-ideation-bench` | an open benchmark with no proven optimum |
| E | `cf-ideation-issue` | a real defect, located and repaired |

There is no lane A skill: the lane is parked, and the evidence lives in
`handoff/algo/PLAN-200-ABCD.md` 2.2.

## The skeleton

Every skill opens with `Map` and closes with `Pitfalls` -> `Checklist` -> `References`.
In between it uses stage names from this list and nothing else:

`What fails` · `Source` · `Package` · `Grader and isolation` · `Control roles` ·
`Gate and calibration` · `Instruction and docs` · `Local gates` · `Submit, receipt, ledger`

Anything that is genuinely lane-specific goes in a section whose name starts with
`Lane specifics:` - that prefix is the reader's signal that the rule does not generalise.

**No numbers.** A number would claim that section 5 is the same stage in every lane, and it is
not: C has no separate grader section, D splits submit from review, E folds the gate into the
control routes. Names travel between lanes, numbers do not.

## What each lane actually has

| Stage | B | C | D | E |
|---|---|---|---|---|
| Map | yes | yes | yes | yes |
| What fails | yes | yes | yes | yes |
| Source | yes | yes | yes | yes |
| Package | yes | yes | yes | yes |
| Grader and isolation | yes | annex | yes | yes |
| Control roles | yes | annex | yes | annex |
| Gate and calibration | yes | yes | yes | yes |
| Instruction and docs | yes | annex | yes | yes |
| Local gates | yes | yes | yes | yes |
| Submit, receipt, ledger | yes | yes | yes | yes |
| Pitfalls / Checklist / References | yes | yes | yes | yes |
| Lane-specific annexes | 0 | 7 | 6 | 2 |

The four skills are 13, 16, 19 and 14 sections. **The counts differ on purpose** - a lane that
does not have a stage does not get an empty section for it. What is identical is the
vocabulary, the first section, the last three, and the meaning of every shared name.

## What the linter enforces

R1 one skill per expected lane · R2 front-matter with a "Use when" description · R3 English only ·
R4 one H1 naming the lane · R5 pitfalls and checklist · R6 last section is References ·
R7 at most 900 lines · R8 `Map` is the first section · R9 the last three are
`Pitfalls` / `Checklist` / `References` in that order · R10 `Source` comes before `Package` ·
R11 every `##` heading is a canonical stage name or starts with `Lane specifics:`.

```powershell
python tools/tb200b/skill_lint.py --strict
```
