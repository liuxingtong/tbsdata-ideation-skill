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
| Aggregation | State the task-level rule before measurement. | In this task, each graph must meet its gate; all must pass for reward 1. |

An **instance** is one input. A **reference** demonstrates attainability. A **cheap control** probes whether an easy method suffices. A **gate** is the required objective value. The **verifier** is the independent scorer.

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
| Reference source | Prefer the strongest reproducible public method for the selected instances and objective. Build its solver or implement the published method in the available runtime. Published solutions may calibrate a gate or seed computation; the shipped reference must compute a feasible answer rather than only print a stored answer. Confirm it emits the required answer, not merely a reported score. | Run a published graph-search method and check the resulting vertex set. |
| Provenance | Original URL, version, usable licence, file hashes and source identity. | Record QOBLIB graph origins and hashes in `provenance.json`. |
| Feasibility | Inputs, reference and verifier fit planned compute, storage and time. | Graph parsing and scoring finish inside the task budget. |

Use published scores only for the same model and objective. Distinguish a feasible solution, a best-known result and a proven bound. Separate measured data, generated inputs and modelling assumptions.

After Section 2, enter the optional variant branch only if the current task pattern calls for variants of a selected task. Otherwise continue directly to Section 3. Each candidate from the branch must still pass Sections 3–5 here.

## 3. Reproduce results and choose the gate

Fix the inputs, information available to the solver, time budget, objective and scoring rule before comparing methods. Run every method through the same shipped evaluator.

| Method or check | What to do | Graph example |
|---|---|---|
| Comparable public results | For a public leaderboard, use the same problem, instance, version, objective and feasibility rules. Obtain each selected solution or runnable method and recompute its result. A displayed score alone is insufficient. When the available runtime is weaker, an adapted method may score differently from the published number; our recomputation is the recorded result, not the leaderboard figure. | Recheck two ranked vertex sets on the exact same graph. |
| Reference | Take a reproducible public method, adapt it to the available runtime when needed, and rerun its actual computation; matching the published score is not required. | Run the adapted method to obtain a feasible vertex set. |
| Gate | Default to another reproducible public result when two comparable results exist; with only one reproducible reference, use its recomputed result. Use our measured values, even if an adapted method scores below its published figure. State whether higher or lower is better and how ties are accepted. | First adapted run gives 198, second gives 196: require at least 196. With only one run, require its measured value. |
| Second solution and independence | Call it a second public solution unless different authorship or method is established. It need not be an independent algorithm, and no minimum margin above the gate is required. | Two submissions from the same search code are two results, not two independent methods. |
| Simple controls | Run suitable simple rules, short search and public solvers to describe actual difficulty. Record their scores and runtimes. During the current production policy, a small starter/reference difference or an alternative missing the gate does not block packaging or review. If a cheap method passes, report the saturation and check whether the intended decision is still substantive. | Record greedy's 195 vertices against the 196 gate without imposing a percentage-gap rule. |
| Numerical tolerance | Calibrate feasibility and floating-point tolerances against the actual numerical model and repeated evaluation. Keep these separate from optimisation-score margins. | Vertex counts are exact integers; a physical simulator may need a justified numerical tolerance. |
| Empty submission | Confirm that doing no work fails. | Submit no vertices. |
| Compare results | Record validity, objective, runtime and pass/fail for every measured method and instance, then apply the task-level rule. An independent scorer check tests verification correctness; it is not a requirement for a second optimisation algorithm to attain the gate. | Count selected vertices against graph edges independently, then apply all instance gates. |
| Decide or reopen | Proceed when source, unresolved optimality, rights, executable reference, scoring and runtime checks hold. Revisit designs rejected solely for starter/reference separation or alternative margin. Keep other documented blockers; report measured saturation honestly. | Reopen a graph design rejected only because greedy was close; do not reopen a proven-optimal instance on that basis. |

## 4. Choose delivery and acceptance

| Delivery | What the contestant receives and submits | How to score it | Main risk to test |
|---|---|---|---|
| Fixed-instance solution | Give all instances and ask for one structured answer per instance. | Check each answer against the constraints, recompute its objective and apply the stated whole-task rule. | A simple method or suitable off-the-shelf solver may already pass. |
| Solver program | Give development instances and an input/output protocol; ask for a program that solves new instances. Freeze evaluation instances before testing. | Run the program on unseen instances, check each output and apply the same rule. | Tuning only for known instance sizes may pass; vary the structure and run public solvers as controls. |

| Acceptance check | Rule | Graph example |
|---|---|---|
| Instance set | Select count and variety by problem structure and total runtime. | Use several graphs with meaningfully different sizes or structures. |
| Input and feasibility | Check format, IDs, types, dimensions, ranges, duplicates and finite values before recomputing constraints and objective. | Verify that selected vertex IDs exist and no selected pair shares an edge, then count vertices. |
| Gate and aggregation | Publish comparison direction, tie handling and aggregation. Use the second-ranked reproducible public result, or the sole reference result, from the same model and actual evaluator. Accept every feasible answer meeting the criterion. | Require at least 196 vertices on this graph, then apply the announced whole-task rule. |

## 5. Build, replay and submit

| Step | Required evidence | Maximum independent set example |
|---|---|---|
| Rebuild | Generate the package from original inputs and fixed dependencies. Preserve hashes and one replay command. | Rebuild graph data and record hashes. |
| Replay | Run reference, available second solutions, simple controls, empty, malformed, forged and timed-out submissions through shipped entry points. Require the reference to pass and invalid answers to fail; record the other outcomes without imposing an alternative-pass or margin rule. | Score actual vertex sets; an alternative below 196 legitimately fails without blocking the task. |
| Verifier trust | Use the organiser's checker when one exists, including a compiled library behind its official command-line wrapper built in the image. For a self-written verifier, replay empty, forged, duplicate and trivially-true answers and show that each is rejected; a checker that only compares shape can accept arbitrary input. | A topology-only forest check accepted 1,514 arbitrary leaf pairs at reward 1 until it was replaced by the official checker. |
| Isolation | Keep hidden truth, reference/authoring files and scoring outputs under trusted verifier control. Bound submitted-program resources and output. | The contestant writes the answer; the verifier reads graphs and computes the score. |
| Image contents | In `environment/Dockerfile`, `COPY data/` when public inputs live there. In `tests/Dockerfile`, copy `tests/test.sh` to `/tests/test.sh` and every directory read by scoring, such as `instances/`. Run `oracle-nop` after building both images because format preflight can miss absent files. | Check that the agent can read the graphs and the verifier can read every scoring input. |
| Platform | Run `format`, `oracle-nop`, `ngrams` and `rubrics`; inspect final attempts, rubric details and matching package hashes. If startup, Docker permission, queue or tunnel fails before task execution, record it as environment evidence, not task quality failure. If `novel` or `difficult` fails, revisit the task decision and controls before editing prose. | Retain the four-check receipt for the exact package version. |

Provide instruction, README sections for Difficulty, Reference solution, Verification and Provenance, fixed environment, reference, independent verifier, controls and replay command. Derive README objective values, gates and control results from actual evaluator runs. Rerun after a package change. Match task duration, schema and resources.

## 6. Engineering optimisation

| Outcome | Action |
|---|---|
| Evidence supports the task | Record source audit, pilot, packaged or platform-verified stage, with source, assumptions, scores, timings, receipts and next step. |
| A simple method or tested agent passes | Record the actual result and difficulty limitation. The current production policy does not reject solely for saturation or a small score difference; do not invent a margin requirement or claim unmeasured difficulty. |
| Review capacity is exhausted | Stop submissions and record the queue state. Use a new folder per batch and keep at most two reviews active. |
