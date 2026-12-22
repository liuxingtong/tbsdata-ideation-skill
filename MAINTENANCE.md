# Skill maintenance

1. Keep all current execution rules in `cf-ideation-bench/SKILL.md`, in English. This file is the sole authority.
2. Organise instructions around source screening, measurement, acceptance, replay and delivery. Each action needs a completion condition.
3. Merge changes into existing rules and remove superseded or conflicting clauses. Avoid required reference files and duplicate contracts.
4. Keep historical failures and individual task evidence in task handoffs or Git history; they are not mandatory reading for new tasks.
5. Edit this repository directly. The task project contains only routing pointers; do not mirror its skills subtree here.
6. Update affected Chinese explanations in Feishu after a rule changes. Identify the English skill as authoritative. Do not maintain ZIP downloads.
7. Verify source provenance, acceptance, executable reference, evaluator trust and actual replay evidence. Structural lint does not establish scientific correctness.

From the task project, run `python tools/tb200b/skill_lint.py --strict` (or pass `--skill` for a differently located checkout). Confirm current entry points contain no ZIP links or required archived references.
