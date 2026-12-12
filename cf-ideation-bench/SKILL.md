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
| Deliverable | Choose a solution, solver, policy or independently checkable certificate to fit the problem. | Submit selected vertices for each graph in `submission.json`. |
| Verification | Independently check validity and recompute the objective. | Check vertex IDs, duplicates and edges between selected vertices, then count vertices. |
| Aggregation | State the task-level rule before measurement. | In this task, each graph must meet its gate; all must pass for reward 1. |

An **instance** is one input. A **reference** demonstrates attainability. A **cheap control** probes whether an easy method suffices. A **gate** is the required objective value. The **verifier** is the independent scorer.

## 2. Find and screen a source

Search scientific or engineering benchmark families in routing, scheduling, graph optimisation, packing and layout. Compare candidate sources with existing tasks and recorded rejections. Screen at most three by metadata, then deepen only a source with evidence and a plausible evaluator. Write a source card covering identity, capability, supplied inputs, decisions, available feedback, source-native limits, acceptance and a decisive control.

| Check | Required evidence | Maximum independent set example |
|---|---|---|
| Inputs and model | Original downloadable instances, explicit constraints, objective and task budget. | Graph files give vertices and edges; maximise selected vertices without adjacent pairs. |
| Scoring | An official checker or complete rules for an independent checker. | Inspect every selected pair against the graph's edges. |
| Difficulty | A reproducible strong method and cheap methods can be compared within the same budget. | Run local search and greedy selection on the same graphs. |
| Provenance | Original URL, version, usable licence, file hashes and source identity. | Record QOBLIB graph origins and hashes in `provenance.json`. |
| Feasibility | Inputs, reference and verifier fit planned compute, storage and time. | Graph parsing and scoring finish inside the task budget. |

Use published scores only for the same model and objective. Distinguish a feasible solution, a best-known result and a proven bound. Separate measured data, generated inputs and modelling assumptions. Candidate sources to screen include MIPLIB 2017, JSPLIB/PSPLIB, BPPLIB, ISPD/ICCAD and unused QOBLIB families. Preserve the rejection evidence for SteinLib, TSPLIB, QAPLIB, QOBLIB network/topology/market-split and PGLib OPF before reopening them.

## 3. Run a decisive pilot

Freeze inputs, available observations, compute budget, objective direction, scoring and aggregation before measuring. Use the same shipped evaluator for every method.

| Submission | Purpose | Maximum independent set example |
|---|---|---|
| Reference | Demonstrate that the gate can be met. | Local search based on a published method. |
| Independent reasonable method | Check that a second implementation passes with headroom. | Another starting strategy and search implementation. |
| Strongest cheap control | Test whether an easy method already passes. Include greedy, random/short search and suitable public solvers. | Greedy selection on the same graphs and budget. |
| Empty submission | Confirm that absent work fails. | No selected vertices submitted. |

Record feasibility, objective, time and pass status for every instance, then apply the full task-level aggregation. Cheap controls must fail that aggregation; an independent reasonable method must pass with measured headroom. Measure the starter-to-reference gap and the independent method's gate margin before building; calibrate acceptable ranges for each problem family. Aim for at least 2% or 10 objective units where meaningful and explain another margin. If a cheap method passes, stop this design, save the result and reconsider the instances, gate or source in a separately frozen experiment. Evaluate the whole work of understanding the model, designing, implementing and debugging the method, rather than solver runtime alone.

For example, the guide records 22 vertices for a starter and 24 for a reference on `brock400-1`. Judge the task on all shipped graphs, using the actual verifier.

## 4. Choose delivery and acceptance

| Delivery | Inputs and submission | Verification and workload | Main pilot risk |
|---|---|---|---|
| Fixed-instance data | Give the full instances and ask for a structured solution per instance (`jobshop-makespan`: six public OR-Library schedules, submitted operation start times in `submission.json`). | Independently check constraints and objective for each instance; apply the stated aggregation (`jobshop`: precedence and machine non-overlap, then makespan; all six gates must pass for reward 1). The contestant solves the supplied optimisation instances; no train/test split or inferred hidden parameter is needed. | A standard solver such as CP-SAT or HiGHS may meet the gates quickly. Run the strongest applicable solver at the planned budget before accepting the design. |
| Solver program | Give development instances and an input/output protocol; ask for a solver (`xl-cvrp-1000-bottleneck`: public coordinates, demands and fleet limit, plus a starter optimising total distance; submit `plan.py`). Freeze independent same-family evaluation instances and sampling before measurement. | Run the submitted program on unseen instances and verify each output (`xl-cvrp`: check capacity, fleet and one visit per customer, then bound the longest route; three held-out instances in this package). This tests a reusable optimisation method rather than prediction from labels. | Size-specific tuning may pass a narrow held-out set; test structural variation and run suitable off-the-shelf solvers as controls. |

These are two delivery forms of algorithmic optimisation. Instance count is task-specific: the examples use six public schedules and three held-out routing instances, but neither count is a universal rule. Choose counts by meaningful structural and size range and total runtime. Validate format, exact instance IDs, types, dimensions, counts, ranges, uniqueness and finite values. Recompute feasibility and objective, then apply the stated aggregation. State gate rules and numerical tolerances publicly; keep specific gate values in the trusted verifier when the design requires it. Calibrate gates from compatible published results or measured starter/reference scores, and verify independent-method headroom through the actual scorer. Accept every answer satisfying the public scientific criterion.

For the independent-set example, validate vertex IDs and independence before counting vertices. The guide's illustrative graph has starter 22, reference 24 and gate 23; all gates need full-task calibration.

## 5. Build, replay and submit

| Step | Required evidence | Maximum independent set example |
|---|---|---|
| Rebuild | Generate the package from original inputs and fixed dependencies. Preserve hashes and one replay command. | Rebuild graph data and record hashes. |
| Replay | Run reference, alternative, cheap, empty, malformed, forged and timed-out submissions through shipped entry points. | Score `submission.json` with the actual grading script. |
| Isolation | Keep hidden truth, reference/authoring files and scoring outputs under trusted verifier control. Bound submitted-program resources and output. | The contestant writes the answer; the verifier reads graphs and computes the score. |
| Image contents | In `environment/Dockerfile`, `COPY data/` when public inputs live there. In `tests/Dockerfile`, copy `tests/test.sh` to `/tests/test.sh` and every directory read by scoring, such as `instances/`. Run `oracle-nop` after building both images because format preflight can miss absent files. | Check that the agent can read the graphs and the verifier can read every scoring input. |
| Platform | Run `format`, `oracle-nop`, `ngrams` and `rubrics`; inspect final attempts, rubric details and matching package hashes. | Retain the four-check receipt for the exact package version. |

Provide instruction, README sections for Difficulty, Reference solution, Verification and Provenance, fixed environment, reference, independent verifier, controls and replay command. Derive README objective values, gates and control results from actual evaluator runs. Rerun after a package change. Match task duration, schema and resources.

## 6. Deliver and continue

| Outcome | Action |
|---|---|
| Evidence supports the task | Record source audit, pilot, packaged or platform-verified stage, with source, assumptions, scores, timings, receipts and next step. |
| Cheap method passes | Save the per-instance evidence and stop the current design. |
| Rollout passes 2/2 | Recalibrate difficulty before counting it. Consider a stronger starter, justified tighter gate, larger instances or a different scientific objective. |
| Review capacity is exhausted | Stop submissions and record the queue state. Use a new folder per batch and keep at most two reviews active. |

For historical source failures and older packages, consult the [archived D workflow](https://github.com/liuxingtong/tbsdata-ideation-skill/blob/main/_archive/lane-workflows/cf-ideation-bench.md).
