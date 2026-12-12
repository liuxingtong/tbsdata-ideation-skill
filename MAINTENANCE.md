# Skill maintenance principles

Apply these principles whenever updating a skill or its Feishu guide.

1. Organise execution text around finding a source, evaluating it, building the task and delivering it. Give each paragraph one action and its completion condition.
2. Keep the D-lane execution rules in its single SKILL.md. Historical lane files remain archived or separate from the current download.
3. Use direct, affirmative instructions. Keep each necessary behavioural boundary in one place.
4. Put historical failures, individual parameters, platform incidents and old commands in references or handoff records. Link them where needed.
5. Merge new findings into existing rules and replace superseded instructions. Remove obsolete, duplicated or conflicting clauses.
6. Aim for at most 80 lines per skill body. Review longer bodies for consolidation; preserve necessary information rather than meeting a mechanical quota.
7. Before publishing, verify source ownership, scientific acceptance, independent evaluation and replay entry points. Synchronise the English Skill, D-lane download and Feishu guidance.
8. Write all model-facing skill instructions and shared contracts in English. Human-facing Feishu guidance may use Chinese and should display the shared rules directly.

Before release, check links from `cf-ideation-bench/SKILL.md`, confirm the D-lane ZIP contains the current directory, and run `python -m zipfile -t cf-ideation-bench.zip` from this repository. The main project has an additional linter at `tools/tb200b/skill_lint.py`; use it only from that project when it supports the current skill layout. Review and experiments establish scientific correctness.
