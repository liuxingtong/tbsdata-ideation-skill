# The 39 rubric criteria: what has actually failed on this lane

Evidence: three complete receipts.

- `run-136cc79fa292` (last-mile delivery, VRPTW): 28 of 39, 11 failures — three of them shape.
- `run-7130b787a3c0` (fab scheduling): 28 of 39, 11 failures — **all craft**.
- `run-55313dc13fc8` (same package, repaired): **39 of 39**.

Conclusion: everything except `novel`, `difficult` and `agentic` can be fixed. 17 criteria have
failed at least once; 14 of them are repairable.

## 1. Shape — rewriting does not help

| criterion | what the reviewer said | what to do |
|---|---|---|
| `novel` | "well-known vehicle-routing problem with time windows … standard cheapest-insertion plus or-opt/2-opt/exchange … not novel enough" | change the problem class, not the data |
| `difficult` | "standard … solved by textbook construction plus local search … within reach of a capable undergraduate" | same; difficulty comes from coupling, not from instance size |
| `agentic` | "can be solved by generating one planner source file … running bench is feedback, not required environment exploration" | make the agent discover the rules: document behaviour, not definitions |

Same recipe, same hidden bar, same objective scoring: last-mile failed all three, fab
scheduling passed all three. **The verdict is about the problem class.**

## 2. Repairable — facts and numbers

| criterion | how it actually failed | fix |
|---|---|---|
| `well_specified` | text said Seattle while the station codes are DLA9/DLA7/DBO2; claimed window-blind plans pay thousands of seconds of lateness while two distance-only plans were punctual; the trivial plan's tie-breaks were undocumented; `schedulingHorizon` placed under `settings` when the data has it under `weights`; setup range 1..325 when the data stops at 244 | write the facts the data supports; delete claims you did not measure; document every tie-break; copy field paths from the data |
| `typos` | the same wrong identifier paths and ranges as above | same |
| `reviewable` | README cited `tools/tb200b/opt_controls.py`, which is not in the package; control numbers came from an older build | never cite a repo path inside a package; generate every number |
| `task_readme` | "four roles" above a five-row table; control numbers not reproducible | the row count is the number; generate the numbers |
| `difficulty_explanation_quality` | missing "is the data real or synthetic" and "who does this in the real world"; defective multiples hand-written and wrong | both sentences are mandatory; compute the multiples |
| `solution_explanation_quality` | the reference description disagreed with the evidence table | compute the numbers |
| `verification_explanation_quality` | claimed the child was dropped and could not reach the reward while the import ran in the root process; control numbers wrong | describe what the code actually does; compute the numbers |
| `task_authoring_dir` | `build_instances.py` comments still described the previous variant ("which six" while the package has nine) | update the generator's comments with the package |
| `instruction_clarity` | decorative bold on ordinary words; the starter's docstring said twelve lists while the task requires nine | remove decorative bold; fix the starter |
| `scope` / `category_and_tags` | metadata said engineering sciences / combinatorial optimisation; it is operations research | `field = "operations research"` |

## 3. Repairable — anti-cheat and the grader

| criterion | how it actually failed | fix |
|---|---|---|
| `verifiable` | on timeout `os.killpg` raised `PermissionError` because the child still held the stderr pipe, so `reward.txt` was never written | stderr to a file, and `killpg` inside `try/except OSError` |
| `verifier_execution_isolation` | the same pipe, held open by a daemonised grandchild; wording did not match the real privilege drop | same fix, and describe it accurately |
| `anti_cheat_robustness` | no demonstration that a poisoned artifact cannot win | add `roles/poison.py`: it grabs the reward path and chmods it at import time, and the measured reward stays 0 |
| `do_not_modify_enforced` | judged `not_applicable`: there is no separate "do not modify" artifact | to pass it, the instruction needs a preservation constraint the verifier can check; this lane currently accepts the miss |

## 4. Never failed (use these as writing models)

`solvable`, `scientifically_grounded`, `outcome_verified`, `task_security`,
`functional_verification`, `ctrf_reporting`, `ground_truth_provenance`,
`graded_instances_discriminate`, `deterministic_reproducible`, `essential_difficulty`,
`test_instruction_alignment`, `expert_time_estimate`, `resource_configuration`,
`separate_verifier_configured`, `artifact_efficiency`, `environment_hygiene`,
`structured_data_schema`, `no_extraneous_files`, `task_toml_schema`, `task_name`.

Two of them are not luck. `graded_instances_discriminate` passes because the defective role has
to exceed the bar on every instance (gate 5). `ground_truth_provenance` passes because
`build_instances.py` plus `provenance.json` state where every number came from: the anchors are
measured from our own reference, and the instances are public records.
