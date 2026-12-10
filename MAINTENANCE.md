# Skill maintenance principles

Apply these principles whenever updating a skill or its Feishu guide.

1. Organise execution text around finding a source, evaluating it, building the task and delivering it. Give each paragraph one action and its completion condition.
2. Maintain shared rules once. Lane skills explain source-specific work; standalone downloads include the shared contract automatically.
3. Use direct, affirmative instructions. Keep each necessary behavioural boundary in one place.
4. Put historical failures, individual parameters, platform incidents and old commands in references or handoff records. Link them where needed.
5. Merge new findings into existing rules and replace superseded instructions. Remove obsolete, duplicated or conflicting clauses.
6. Aim for at most 80 lines per skill body. Review longer bodies for consolidation; preserve necessary information rather than meeting a mechanical quota.
7. Before publishing, verify source ownership, scientific acceptance, independent evaluation and replay entry points. Synchronise execution text, download archives and Feishu guidance.
8. Write all model-facing skill instructions and shared contracts in English. Human-facing Feishu guidance may use Chinese and should display the shared rules directly.

Run `python tools/tb200b/skill_lint.py --strict`. This checks structure, length and required links; review and experiments establish scientific correctness.
