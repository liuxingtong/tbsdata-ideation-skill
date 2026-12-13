---
name: cf-ideation-bench
description: Use when building scientific optimisation tasks from open benchmarks (lane D).
---

# Lane D: open scientific optimisation benchmarks

Use this skill for lane D. Count each underlying scientific source once. The [Chinese guide](https://my.feishu.cn/wiki/HCu0wrHeciIpRzkw1n8ct8ERnXG) presents the same workflow with a running maximum-independent-set example.

## 1. Task pattern

| Part | Rule | Maximum independent set example |
|---|---|---|
| Source | Use an open scientific or engineering benchmark with downloadable instances, constraints, objective and checkable rules. The task as posed has no accepted unique optimal answer. | QOBLIB supplies graphs made of vertices and edges. |
| Decision | Optimise a numerical objective under the source's constraints. | Select as many mutually nonadjacent vertices as possible. |
| Deliverable | Choose a fixed-instance solution or solver program to fit the problem. | Submit selected vertices for each graph in `submission.json`. |
| Verification | Independently check validity and recompute the objective. | Check vertex IDs, duplicates and edges between selected vertices, then count vertices. |
| Aggregation | State the task-level rule before measurement. | In this task, each graph must meet its gate; all must pass for reward 1. |

An **instance** is one input. A **reference** demonstrates attainability. A **cheap control** probes whether an easy method suffices. A **gate** is the required objective value. The **verifier** is the independent scorer.

## 2. Find and screen a source

| Step | Action | Graph example |
|---|---|---|
| Find a direction | Search open benchmarks for real scientific or engineering problems in routing, scheduling, graph optimisation, packing or layout. | Find a source with graph files and a vertex-selection problem. |
| Check existing work | Look for tasks using the same underlying source and read why earlier designs were rejected. | Check whether these graphs were already used. |
| Screen candidates | Review metadata, rules and licence for at most three sources per batch; deepen one with source evidence and an independent evaluator. | Confirm that graphs are downloadable and selected vertices can be checked against edges. |
| Write a source card | Record source identity, intended decision, given inputs, available feedback, native limits, acceptance and the decisive simple control. | Record graph provenance, selection rules, the no-edge constraint and a greedy control result. |

| Check | Required evidence | Maximum independent set example |
|---|---|---|
| Inputs and model | Original downloadable instances, explicit constraints, objective and task budget. | Graph files give vertices and edges; maximise selected vertices without adjacent pairs. |
| Scoring | An official checker or complete rules for an independent checker. | Inspect every selected pair against the graph's edges. |
| Difficulty | A reproducible strong method and cheap methods can be compared within the same budget. | Run local search and greedy selection on the same graphs. |
| Reference source | Name where the reference comes from before measuring: build an organiser or published solver, use organiser-published solution files, or write it in the runtime actually available. If none of the three holds, stop the source. A published solution may calibrate the gate or seed a solver, but the shipped reference must compute: a program that only prints a stored answer is rejected by the solution-quality criterion. | MIPLIB publishes `sorrell7.sol.gz` with objective -198, so the reference is a download and a recomputation, not a solver; shipping a `solve.sh` that only cats that file failed review with "directly emits the final answer". |
| Provenance | Original URL, version, usable licence, file hashes and source identity. | Record QOBLIB graph origins and hashes in `provenance.json`. |
| Feasibility | Inputs, reference and verifier fit planned compute, storage and time. | Graph parsing and scoring finish inside the task budget. |

Use published scores only for the same model and objective. Distinguish a feasible solution, a best-known result and a proven bound. Separate measured data, generated inputs and modelling assumptions. Candidate sources to screen include MIPLIB 2017, JSPLIB/PSPLIB, BPPLIB, ISPD/ICCAD and unused QOBLIB families. Before revisiting previously rejected SteinLib, TSPLIB, QAPLIB, QOBLIB network/topology/market-split or PGLib OPF designs, read the failure evidence for the specific tested instances and scoring rule.

## 3. Run a decisive pilot

Fix the inputs, information available to the solver, time budget, objective and scoring rule before comparing methods. Run every method through the same shipped evaluator.

| Method or check | What to do | Graph example |
|---|---|---|
| Reference | Run a credible method to show that the required score is reachable. | Search for a set of nonadjacent vertices. |
| Independent alternative | Run another reasonable implementation to check that the gate admits more than one method. | Change the search and starting strategy. |
| Cheap control | Run simple rules, short random search and suitable public solvers at the same budget. | Repeatedly select an available vertex using a simple rule. |
| Bandwidth position | Place the cheap control on the line from the starter to the reference. The gate sits at the chosen alpha of that line, and the cheap control must fall on the far side of it. If the cheap control is within alpha of the reference, no gate separates the two and the source is dead. Record the position, alpha and the reference's margin; margins below a few percent are allowed when the reference is deterministic. | Greedy 152 vertices, published 198, gate at 40 % from the reference is 179.6: greedy fails, the published solution passes. |
| Empty submission | Confirm that doing no work fails. | Submit no vertices. |
| Compare results | For every instance record validity, objective, runtime and pass/fail; then apply the task-level rule. Measure the difference between cheap and strong methods and the alternative's margin above the gate. | Count selected vertices on each graph and check whether the whole submission passes. |
| Decide | Continue only if a reasonable alternative passes with a reliable margin while cheap controls fail. If a cheap method passes, record the result and revise or abandon the design. Evaluate the work of understanding, designing, implementing and debugging the method. | A greedy set reaching the full-task gate means the current graph selection or gate needs revision. |

## 4. Choose delivery and acceptance

| Delivery | What the contestant receives and submits | How to score it | Main risk to test |
|---|---|---|---|
| Fixed-instance solution | Give all instances and ask for one structured answer per instance. | Check each answer against the constraints, recompute its objective and apply the stated whole-task rule. | A simple method or suitable off-the-shelf solver may already pass. |
| Solver program | Give development instances and an input/output protocol; ask for a program that solves new instances. Freeze evaluation instances before testing. | Run the program on unseen instances, check each output and apply the same rule. | Tuning only for known instance sizes may pass; vary the structure and run public solvers as controls. |

| Acceptance check | Rule | Graph example |
|---|---|---|
| Instance set | Select count and variety by problem structure and total runtime. | Use several graphs with meaningfully different sizes or structures. |
| Input and feasibility | Check format, IDs, types, dimensions, ranges, duplicates and finite values before recomputing constraints and objective. | Verify that selected vertex IDs exist and no selected pair shares an edge, then count vertices. |
| Gate and aggregation | Publish how scores are compared and combined. Calibrate gates using results from the same model and the actual evaluator. Accept every answer meeting the criterion. | Check each graph's vertex count against its gate, then apply the announced whole-task rule. |

## 5. Build, replay and submit

| Step | Required evidence | Maximum independent set example |
|---|---|---|
| Rebuild | Generate the package from original inputs and fixed dependencies. Preserve hashes and one replay command. | Rebuild graph data and record hashes. |
| Replay | Run reference, alternative, cheap, empty, malformed, forged and timed-out submissions through shipped entry points. | Score `submission.json` with the actual grading script. |
| Verifier trust | Use the organiser's checker when one exists, including a compiled library behind its official command-line wrapper built in the image. For a self-written verifier, replay empty, forged, duplicate and trivially-true answers and show that each is rejected; a checker that only compares shape can accept arbitrary input. | A topology-only forest check accepted 1,514 arbitrary leaf pairs at reward 1 until it was replaced by the official checker. |
| Isolation | Keep hidden truth, reference/authoring files and scoring outputs under trusted verifier control. Bound submitted-program resources and output. | The contestant writes the answer; the verifier reads graphs and computes the score. |
| Image contents | In `environment/Dockerfile`, `COPY data/` when public inputs live there. In `tests/Dockerfile`, copy `tests/test.sh` to `/tests/test.sh` and every directory read by scoring, such as `instances/`. Run `oracle-nop` after building both images because format preflight can miss absent files. | Check that the agent can read the graphs and the verifier can read every scoring input. |
| Platform | Run `format`, `oracle-nop`, `ngrams` and `rubrics`; inspect final attempts, rubric details and matching package hashes. | Retain the four-check receipt for the exact package version. |

Provide instruction, README sections for Difficulty, Reference solution, Verification and Provenance, fixed environment, reference, independent verifier, controls and replay command. Derive README objective values, gates and control results from actual evaluator runs. Rerun after a package change. Match task duration, schema and resources.

## 6. Engineering optimisation

| Outcome | Action |
|---|---|
| Evidence supports the task | Record source audit, pilot, packaged or platform-verified stage, with source, assumptions, scores, timings, receipts and next step. |
| Cheap method passes | Save the per-instance evidence and stop the current design. |
| The tested agent repeatedly passes | Recalibrate difficulty before counting it. Consider a stronger starter, justified tighter gate, larger instances or a different scientific objective. |
| Review capacity is exhausted | Stop submissions and record the queue state. Use a new folder per batch and keep at most two reviews active. |

For historical source failures and older packages, consult the [archived D workflow](https://github.com/liuxingtong/tbsdata-ideation-skill/blob/main/_archive/lane-workflows/cf-ideation-bench.md).
