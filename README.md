# Scientific optimisation task skills

Four source routes, one scientific task standard. Similar task types are welcome; each underlying scientific source is counted once.

| Lane | Source | Entry point |
|---|---|---|
| B | Scientific papers | [Paper workflow](cf-ideation-opt/SKILL.md) |
| C | Real experimental or operational records | [Record workflow](cf-ideation-record/SKILL.md) |
| D | Open scientific benchmarks | [Benchmark workflow](cf-ideation-bench/SKILL.md) |
| E | Documented scientific optimisation failures and accepted improvements | [Issue workflow](cf-ideation-issue/SKILL.md) |

Each workflow keeps four entry points: find a source, evaluate a candidate, build the task, deliver and continue. Sourcing starts from a shared capability gap and an eight-line condition card; metadata screening precedes deep reading. Source counts, capability evidence and instance counts are separate.

## Shared rules

Read the [author contract](cf-ideation-opt/references/author-contract.md) and [maintenance principles](MAINTENANCE.md). The author contract has one maintained source in the main repository: `handoff/algo/prompts/COMMON.md`. Its four identical copies are generated so each lane installs independently.

Source ledgers, evaluation evidence and package-specific lessons live in each lane's `references/`. Earlier workflows and retired skills have a [historical index](https://github.com/liuxingtong/tbsdata-ideation-skill/blob/main/_archive/README.md); they supply evidence and context rather than current instructions.

## Downloads and updates

Use `lane-skills.zip` for all four workflows, or the matching `cf-ideation-*.zip` for one lane. Archives are generated from the directories. Historical workflows stay outside current downloads.

Update the main repository's `skills/` source and shared contract, then run:

```sh
python tools/tb200b/skill_lint.py --strict
python tools/tb200b/check_skill_doc.py
python tools/tb200b/pack_skills.py --bundle
python tools/tb200b/pack_skills.py --check
```

Publish the verified files to the standalone skill repository and synchronise the Feishu guide when its instructions change.
