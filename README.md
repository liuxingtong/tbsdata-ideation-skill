---
name: skills
description: Use when adding or editing a lane skill. The eighteen sections every lane skill shares, the one own section each lane adds, and the rules that keep the four from drifting apart again.
---

# The lane skills

All four lanes produce scientific optimisation tasks. The lane identifies the source.

Use a documented model, meaningful constraints and a measured objective under an explicit budget. Choose the required artifact to fit the problem. For reusable methods, grade on held-out instances. The reference and an independent alternative must pass; the strongest cheap baseline must fail.

Record the scientific seed: original paper, dataset, benchmark family or upstream issue, plus its underlying problem. Check this identity across lanes. Related sources describing the same problem share a seed. New random seeds, sizes and parameter settings are variants. Similar task types from independent scientific sources are allowed.

Four lanes, four skills, one flat shape: **18 shared sections in a fixed order, then exactly one
own section**. `tools/tb200b/skill_lint.py` is the referee; `tools/tb200b/skill_skeleton.py` is the
single source of truth about what the skeleton is, imported by both the linter and the doc
generator, so the files, the lint and the Feishu page cannot disagree.

| Lane | Skill | Job | Own section |
|---|---|---|---|
| B | `cf-ideation-opt` | a paper-defined optimisation problem | `Paper mining` |
| C | `cf-ideation-record` | instances that are real recorded data | `Record mining` |
| D | `cf-ideation-bench` | an open benchmark with no proven optimum | `Suite mining` |
| E | `cf-ideation-issue` | an upstream optimisation bottleneck or method failure | `Defect mining` |

No lane A skill: the lane is parked, evidence in `handoff/algo/PLAN-200-ABCD.md` 2.2.

## The eighteen shared sections

In this order, in every skill:

| # | Section | What it answers |
|---:|---|---|
| 1 | `Map` | what this lane builds, when to use it, and how to read the body |
| 2 | `What fails` | how a task on this lane dies, with the verdicts we actually got |
| 3 | `Source audit` | admission test, audit of the claim, provenance, the `novel` paragraph |
| 4 | `Package` | the package contract and the build order |
| 5 | `Starter isolation` | what ships must not contain the answer |
| 6 | `Grader and isolation` | how the number is computed and what the submission cannot touch |
| 7 | `Control roles` | reference 1, alternative 1, naive 0, empty 0 |
| 8 | `Gate and calibration` | the threshold and its two anchors |
| 9 | `Instruction and docs` | what the instruction says and what the README must carry |
| 10 | `Local gates` | the static checks before a review slot is spent |
| 11 | `Local review` | the same 39 criteria, locally, in minutes |
| 12 | `Submit, receipt, ledger` | submit, read the verdict, record it |
| 13 | `Batch loop` | the loop when you run several tasks at a time |
| 14 | `Receipt failures` | which verdicts are fixable and which are shape |
| 15 | `Scale and ceilings` | the 2 core / 4096 MB budget and the dead ends |
| 16 | `Pitfalls` | failures already paid for |
| 17 | `Checklist` | the last pass before submitting |
| 18 | `References` | the files to open next |

The one own section sits at position 3, immediately after `What fails`: you cannot audit a source
you have not mined.

## There is no `Source` section

`Source` and `<X> mining` both answered "where does the material come from", so each skill grew two
half-answers that contradicted each other: the shared heading said different things in different
lanes, and the lane-specific conditions lived in the section every lane was supposed to share.

They are merged. The own section now carries **where the material comes from, what makes it
acceptable on this lane, what has already died there**. `Source audit` carries the shared discipline
that applies to all four: the five-item admission test, the three questions about the claim itself,
the provenance record, and the paragraph that earns `novel`. Mine, then audit.

## What the linter enforces

R1 one skill per expected lane · R2 front-matter whose description starts with "Use when" ·
R3 English only · R4 one H1 naming the lane · R5 a pitfalls section and a checklist section ·
R6 last section is `References` · R7 at most 900 lines · R8 `Map` is first ·
R9 the last three are `Pitfalls`, `Checklist`, `References` ·
R10 exactly one own section named `<X> mining`, at position 3, and no `Source` section ·
R11 no `Lane specifics:` prefix (the annex device is retired) ·
R12 the 18 shared sections, in order, once each · R13 no mojibake.

R13 exists because a PowerShell `Get-Content`/`Set-Content` round trip once turned every dash,
inequality sign and multiplication sign in two skills into GBK mojibake, silently. Edit these files
with a UTF-8 tool, and let the linter catch what slips through.

```powershell
python tools/tb200b/skill_lint.py --strict
```

## Changing a skill

1. Edit `skills/<skill>/SKILL.md`.
2. `python tools/tb200b/skill_lint.py --strict` - fix every finding, do not add an exception.
3. `python tools/tb200b/render_skill_index.py` - regenerates section 3 of `handoff/algo/PLAN-DOC.md`.
4. `python tools/tb200b/check_skill_doc.py` - every backticked token in a doc gloss must appear in
   that section; a shared gloss that no longer fits one lane needs a note, not a silent exception.
5. `python tools/tb200b/skill_smoke.py --check` - every command the skill tells a lane to run must
   still resolve, and every `tools/` script must still start.
6. Rebuild the zips (`python tools/tb200b/pack_skills.py --bundle`) and republish the page; a stale
   zip is a second copy that will disagree with the file it was cut from.

## Shipping the set as one file

`python tools/tb200b/pack_skills.py --bundle` also writes `skills/lane-skills.zip`: the four
directories, this note, and a `VERSION.txt` with the cut date, the commit and each skill's line and
section count. It is **generated** - the four directories stay the only source, and the bundle is
re-cut and byte-compared by the same command that cuts the per-skill zips, so it cannot drift without
the tool saying so.

Four separate skills remain the working form. One merged skill would have to re-create the ownership
question this skeleton exists to settle (which section is shared, which is a lane's), and it would
put four lanes' evidence in one file that every lane edits.

## This directory also has its own repository

Online: **https://github.com/liuxingtong/tbsdata-ideation-skill** (local mirror at
`../tb200b-lane-skills`, tag `v2026.12.09` marks the first cut).

`skills/` is mirrored there by `python tools/tb200b/mirror_skills.py`: it cuts this directory out of
the main history (`git subtree split --prefix=skills`), fast-forwards the mirror to that commit, and
with `--push` sends it to GitHub. The mirror therefore carries **every commit that touched these
files**, not just release snapshots, and the two cannot disagree about content - only about how many
commits ago the last cut happened (`--check` says which).

The main repo stays the source. Do not edit the mirror: the next sync overwrites it. The mirror only
ever sees committed states, because `subtree split` rewrites commits - commit here first, then mirror:

```powershell
python tools/tb200b/mirror_skills.py --push
```
