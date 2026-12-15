---
name: cf-ideation-bench
description: Use when building scientific optimisation tasks from open benchmarks (lane D).
---

# Lane D: open scientific optimisation benchmarks

This file is the sole authority for task acceptance, scoring, delivery and review. Count each underlying scientific source once. The optional [variant branch](../cf-ideation-variants/SKILL.md) proposes candidates only when the current task pattern calls for variants; it does not change these rules. The [Chinese guide](https://my.feishu.cn/wiki/HCu0wrHeciIpRzkw1n8ct8ERnXG) explains the workflow with a running maximum-independent-set example; resolve wording differences using this skill.

## 1. Task pattern

| Part | Rule | Maximum independent set example |
|---|---|---|
| Source | Use an open scientific or engineering optimisation benchmark with downloadable instances, constraints, objective and checkable rules. Select instances whose global optimum has not been established. | Use a QOBLIB graph with a best-known feasible set but no matching optimality certificate. |
| Decision | Optimise a numerical objective under the source's constraints. | Select as many mutually nonadjacent vertices as possible. |
| Deliverable | Choose a fixed-instance solution or solver program to fit the problem. | Submit selected vertices for each graph in `submission.json`. |
| Verification | Independently check validity and recompute the objective. | Check vertex IDs, duplicates and edges between selected vertices, then count vertices. |
| Aggregation | State the feasibility requirements and how instance scores combine before rollout. New tasks award continuous credit for objective quality. | Normalize the vertex count separately for each graph and average the scores with equal weights. |

An **instance** is one input. A **reference** demonstrates attainability. A **cheap control** probes whether an easy method suffices. A **scoring anchor** is a measured objective value used to define the scoring interval. The **verifier** is the independent scorer.

## 2. Find and screen a source

| Step | Action | Graph example |
|---|---|---|
| Find a direction | Search open benchmarks for real scientific or engineering decisions, including physical design, scientific simulation, networks, scheduling and layout; these examples do not restrict the domains. | Find a source with graph files and a vertex-selection problem. |
| Check existing work | Look for tasks using the same underlying source and read why earlier designs were rejected. Check whether candidate instances or answer vectors are already used or publicly available. | Check whether these graphs were already used and whether published vertex sets would reveal the answers. |
| Screen candidates | Review metadata, rules and licence for at most three sources per batch; deepen one with source evidence and an independent evaluator. | Confirm that graphs are downloadable and selected vertices can be checked against edges. |
| Write a source card | Record source identity, intended decision, given inputs, available feedback, native limits, acceptance and the decisive simple control. | Record graph provenance, selection rules, the no-edge constraint and a greedy control result. |

| Check | Required evidence | Maximum independent set example |
|---|---|---|
| Inputs and model | Original downloadable instances, explicit constraints, objective and task budget. For a variant, pilot whether the changed condition actually creates a feasible decision or trade-off; stop that branch if it is inert or leaves no feasible interval. | Graph files give vertices and edges; maximise selected vertices without adjacent pairs. |
| Scoring | An official checker or complete rules for an independent checker. Recompute the objective from the submitted answer; do not trust a printed score. | Inspect every selected pair against the graph's edges. |
| Reference and comparison | Obtain a reproducible strong method and measure suitable simple methods. Record their information and compute budgets. Their score difference is diagnostic, not a minimum-gap admission rule. | Measure public local search and greedy selection without requiring a fixed difference. |
| Reference source | Prefer the strongest reproducible public method for the selected instances and objective. Build its solver or implement the published method in the available runtime. Published solutions may help calibrate the scoring anchors or seed computation. Replay the shipped reference and confirm it computes and emits a feasible answer in the required format. | Run a published graph-search method and check the resulting vertex set. |
| Provenance | Original URL, version, usable licence, file hashes and source identity. | Record QOBLIB graph origins and hashes in `provenance.json`. |
| Feasibility | Inputs, reference and verifier fit planned compute, storage and time. | Graph parsing and scoring finish inside the task budget. |

Use published scores only for the same model and objective. Distinguish a feasible solution, a best-known result and a proven bound. Separate measured data, generated inputs and modelling assumptions.

After Section 2, enter the optional variant branch only if the current task pattern calls for variants of a selected task. Otherwise continue directly to Section 3. Each candidate from the branch must still pass Sections 3–5 here.

## 3. Reproduce results and calibrate the scoring interval

Fix the inputs, solver information, objective and available compute before comparing methods. Run all controls through the same shipped evaluator. Freeze the scoring interval before rollout.

| Method or check | What to do | Graph example |
|---|---|---|
| Comparable public results | For a public leaderboard, use the same problem, instance, version, objective and feasibility rules. Obtain each selected solution or runnable method and recompute its result. A displayed score alone is insufficient. When the available runtime is weaker, an adapted method may score differently from the published number; our recomputation is the recorded result, not the leaderboard figure. | Recheck two ranked vertex sets on the exact same graph. |
| Reference | Take a reproducible public method, adapt it to the available runtime when needed, and rerun its actual computation; matching the published score is not required. | Run the adapted method to obtain a feasible vertex set. |
| Scoring anchors | Use a measured simple feasible baseline as the zero-credit anchor and a strong, reproducible result on the same instance as the full-credit anchor. A strong benchmark result qualifies when it can be independently rescored and replayed by the reference under the review budget. Record both anchors, units and provenance. A known theoretical bound is useful context for remaining headroom. | Greedy reaches 190 vertices and the shipped reference reaches 200. Use 190 and 200 as the anchors. |
| Score conversion | For objective value `x`, zero-credit anchor `a` and full-credit anchor `b`, use `clip((x - a) / (b - a), 0, 1)` after checking feasibility. The same formula works for minimization when `b < a`. An invalid or empty submission scores 0. Keep raw objectives alongside normalized scores, including improvements beyond the full-credit anchor. | 195 vertices gives 0.5, 198 gives 0.8, and 200 gives 1. An invalid vertex set scores 0. |
| Second solution and independence | Record other reproducible results for calibration. Label methods as independent only when different authorship or approach is established. | The second public run reaches 196 and scores 0.6. |
| Simple controls | Run the starter if shipped, a cheap feasible rule, and a stronger method. Check that feasible intermediate answers earn intermediate scores and that the cheap control does not routinely saturate. For noisy objectives repeat evaluations with fixed seeds or a fixed evaluation protocol. If anchors coincide, improvements disappear into noise, or simple methods reach the ceiling, adjust the evidence-backed anchors or change the instances. Select the range before seeing rollout results. | A small but repeatable 190–200 spread gives ten observable increments. If every method reaches 200, choose a more discriminating instance. |
| Numerical tolerance | Calibrate feasibility and floating-point tolerances against the actual numerical model and repeated evaluation. Keep these separate from optimisation-score margins. | Vertex counts are exact integers; a physical simulator may need a justified numerical tolerance. |
| Empty submission | Confirm that doing no work fails. | Submit no vertices. |
| Compare results | Record validity, raw objective, normalized score and runtime by method and instance, then apply the task-level rule. Use a minimum or a mandatory per-instance validity check only when the scientific task requires every case to succeed. Publish weights and any such requirement. | Compare per-graph scores and average them. Reject submissions with missing graphs when all graphs are required deliverables. |
| Decide or reopen | Proceed when source, unresolved optimality, rights, executable reference, scoring and runtime checks hold. A small reproducible score spread can be useful. Preserve documented blockers and report measured saturation. | Keep a graph instance with a small but reliably distinguishable spread. |

## 4. Choose delivery and acceptance

| Delivery | What the contestant receives and submits | How to score it | Main risk to test |
|---|---|---|---|
| Fixed-instance solution | Give all instances and ask for one structured answer per instance. | Check each answer against the constraints, recompute its objective and apply the stated whole-task rule. | A simple method or suitable off-the-shelf solver may already pass. |
| Solver program | Give development instances and an input/output protocol; ask for a program that solves new instances. Freeze evaluation instances before testing. | Run the program on unseen instances, check each output and apply the same rule. | Tuning only for known instance sizes may pass; vary the structure and run public solvers as controls. |

| Acceptance check | Rule | Graph example |
|---|---|---|
| Instance set | Select count and variety by problem structure and total runtime. | Use several graphs with meaningfully different sizes or structures. |
| Agent instruction | Specify the inputs, deliverable, feasibility rules, objective and units, tolerances, all gating metrics, aggregation and any separate submission runtime limits. State which evaluation cases are held out when applicable. Leave the choice of method open. Use examples to explain the format and acceptance rules; keep reference-specific construction, search order and tuned settings in author documentation. | State how to submit and count an independent set, which graphs must pass and how ties are handled. Leave vertex ordering and search moves to the agent. |
| Input and feasibility | Check format, IDs, types, dimensions, ranges, duplicates and finite values before recomputing constraints and objective. | Verify that selected vertex IDs exist and no selected pair shares an edge, then count vertices. |
| Scoring and aggregation | Publish the objective direction, score formula, anchors, feasibility requirements and aggregation. Apply the same rule to every candidate. Interpret rollout quality using the numeric reward and raw objective. A platform pass flag that turns true at reward 1 only indicates the top of the scale. | Each improvement inside the announced interval earns credit. |
| Feedback and stopping | Let the agent submit and score candidates repeatedly through a read-only evaluation interface. Use a rollout cap of 200 harness steps, with an option to finish early when the agent judges that further improvement is unlikely. Define the step unit in the run configuration and verify that the harness enforces it. Keep the best valid candidate for final scoring. For fixed instances, return validity, raw objective and score. For hidden cases, give iterative feedback on development instances and keep final holdout feedback out of the tuning loop. | Check a new vertex set, show its score and let the agent keep the best set found. |
| Runtime | When the schema or platform requires a wall-clock timeout, use a task-specific safety limit derived from measured runtime and keep it consistent with the instruction. Set evaluator or submission timeouts separately where needed. | Allow enough wall-clock time for repeated graph checks within the 200-step rollout cap. |

## 5. Build, replay and submit

| Step | Required evidence | Maximum independent set example |
|---|---|---|
| Rebuild | Generate the package from original inputs and fixed dependencies. Preserve hashes and one replay command. | Rebuild graph data and record hashes. |
| Replay | Run the reference, an intermediate feasible answer, simple controls, empty, malformed, forged and timed-out submissions through shipped entry points. Confirm that the shipped reference earns 1 and no work earns 0 for the platform's oracle-nop review, intermediate answers earn fractional scores, and invalid answers earn 0. Exercise repeated feedback, best-answer retention and early stop or the 200-step cap on the actual rollout entry point. | Confirm that the 200-vertex reference earns 1, the 195-vertex answer earns 0.5, and a set with adjacent vertices earns 0. |
| Verifier trust | Use the organiser's checker when one exists, including a compiled library behind its official command-line wrapper built in the image. For a self-written verifier, replay empty, forged, duplicate and trivially-true answers and show that each is rejected; a checker that only compares shape can accept arbitrary input. | A topology-only forest check accepted 1,514 arbitrary leaf pairs at reward 1 until it was replaced by the official checker. |
| Isolation | Keep reference code, author evidence, tuned settings and answer seeds outside the agent environment. Keep hidden truth and scoring outputs under trusted verifier control. Bound submitted-program resources and output. | The contestant writes the answer; the verifier reads graphs and computes the score. |
| Image contents | In `environment/Dockerfile`, `COPY data/` when public inputs live there. Before freezing, inspect the built agent image and files made available at launch, including public README files, scripts, configs, data and bundled examples. Compare any task-specific solver or seed with the shipped reference. Keep public checkers focused on evaluating candidate outputs. If a starter is intentional, document its role and replay it through the actual grader to measure how far it gets. In `tests/Dockerfile`, copy `tests/test.sh` to `/tests/test.sh` and every scoring input. Run `oracle-nop` after both images build. | Check that the agent can read the graphs and a feasibility checker, and that reference-selected vertices and tuned search settings are outside its image. |
| Author README | In the top-level README, describe the scientific difficulty, the reference's actual method and command, verification and provenance. Record the measured anchors, controls, replay results, feedback and step budget, runtime accounting, and any seeds or precomputed inputs. Keep the author README outside the agent image. | Document the measured 190 and 200 anchors, the reference search and how the verifier checks each graph. |
| Platform | Run `format`, `oracle-nop`, `ngrams` and `rubrics`; inspect final attempts, rubric details and matching package hashes. If startup, Docker permission, queue or tunnel fails before task execution, record it as environment evidence, not task quality failure. If `novel` or `difficult` fails, revisit the task decision and controls before editing prose. | Retain the four-check receipt for the exact package version. |

Ship the fixed environment, reference, independent verifier, controls and replay command. Rerun after a package change. Apply the continuous scoring and rollout budget to new tasks. Previously delivered task versions keep their original scoring and budget.

## 6. Engineering optimisation

| Outcome | Action |
|---|---|
| Evidence supports the task | Record source audit, pilot, packaged or platform-verified stage, with source, assumptions, scores, timings, receipts and next step. |
| A simple method or tested agent reaches the ceiling | Keep its raw objective and normalized score. Review the anchors and instances if the pilot repeatedly saturates. |
| Review capacity is exhausted | Stop submissions and record the queue state. Use a new folder per batch and keep at most two reviews active. |
