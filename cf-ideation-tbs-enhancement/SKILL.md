---
name: cf-ideation-tbs-enhancement
description: Use optionally after source screening to pilot TBS-style scientific optimisation tasks with realistic disturbances, dependent decisions, or generalisation across unseen cases.
---

# Optional TBS-style enhancement branch (experimental)

Enter this branch between Sections 2 and 3 of [cf-ideation-bench](../cf-ideation-bench/SKILL.md) when the current task pattern calls for TBS-style enhancement. Start from a screened task with an independently checkable objective. The main skill remains the sole authority for acceptance, scoring, delivery, replay and review.

## 1. Identify the decision to strengthen

Record the original task's decision, inputs, constraints, objective, reference, and strongest measured simple control. Reuse the original pilot and rollout evidence when comparable. Identify a realistic weakness in the original task that the enhancement should address, such as a plan that fails under operating disturbances or a solver that works only on familiar instances.

## 2. Add a meaningful scientific or engineering condition

Choose one or more of the following patterns as justified by the problem. Record the scientific or engineering basis, assumptions and realistic parameter ranges. Identify which decisions change and what evidence would distinguish a capable solution.

| Pattern | Design | Example |
|---|---|---|
| Realistic disturbances | Introduce conditions that affect feasibility or objective quality, such as equipment outages, measurement uncertainty, manufacturing tolerances or changes in resources. | A warehouse route must remain feasible during gate closures. |
| Long-horizon dependencies | Link earlier commitments to later execution or recovery. Define the persistent state, information available at each stage and permissible actions; test whether an earlier choice genuinely constrains later decisions. | Reserve resources before a production disruption, then reschedule with only the remaining capacity. |
| Generalisation and boundary cases | Use development cases and independent held-out cases spanning plausible operating regimes and extremes. Freeze the evaluation cases and disclose the applicable input ranges, feasibility and objective rules. | Optimise an optical design across a range of fabrication tolerances. |

Rebuild the input and delivery contract, reference method and verifier wherever the changed condition affects them. Provide all acceptance requirements to the agent while keeping held-out instances, reference methods and scoring anchors isolated as required by the main skill.

## 3. Prune and recalibrate

Pilot the original reference under the changed rules, a straightforward adaptation, applicable generic methods, and a stronger method. Check whether the disturbance matters, commitments constrain subsequent actions and held-out cases distinguish generalisation. Drop or revise candidates where simple adaptation already reaches the intended ceiling, the new condition is effectively inert, or the feasible decision space collapses.

For promising candidates, rerun Sections 3–5 of the main skill. Measure an executable reference from a clean start, an independent alternative and the strongest simple control through the final verifier. Recalibrate the anchors for the changed objective and confirm cross-environment numerical consistency, runtime and isolation. Preserve the changed condition and comparison evidence in the author ledger.

## 4. Evaluate the enhancement

When assessing whether the branch improves task quality, compare the original and enhanced tasks with equal model, harness and rollout budgets. Use repeated runs (four per version in the current pilot) and retain the valid raw objectives, reward distribution, full- and zero-credit frequency, steps, input and output tokens, cost and review outcomes. Examine traces to determine whether extra work reflects the intended scientific decision. Reuse comparable archived baseline runs. Treat longer traces and higher costs as evidence of benefit only when the underlying scientific decision and discrimination also improve.

This branch is experimental. A pilot is promising when the enhanced decision is substantive, the reference and controls remain reproducible, and the paired evidence supports improved discrimination without compromising review quality. Record inconclusive or adverse results and refine or stop those candidates. Every retained task still follows the main skill's complete acceptance workflow.
