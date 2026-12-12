---
name: cf-ideation-bench
description: Use when sourcing scientific optimisation tasks from open scientific benchmarks (lane D).
---

# Lane D: scientific optimisation from open scientific benchmarks

Use this workflow only for lane D open-benchmark sourcing. Count each underlying scientific source once.

## Find a source

Start from existing tasks and the rejection cache. Search scientific or engineering benchmark families in routing, scheduling, graph optimisation, packing and layout. Require downloadable instances, explicit constraints and objectives, a reproducible checker or independently implementable rules, a usable licence and no accepted unique answer for the task as posed. Check that the instance, evaluator and reference fit the planned runtime and resources. Screen at most three sources using metadata, write a source card covering identity, capability, supplied inputs, decisions, available feedback, native limits, acceptance and the decisive control, then deepen only candidates with source-backed conditions and a plausible evaluator.

Save the original URL, version, licence, input hashes and scientific seed identity. Distinguish measurements, author-generated inputs and modelling assumptions.

## Evaluate a candidate

Name the decision the task requires. Compare a simple method and a substantive method on the same instances and budget. Record proposed, pilot-tested and contrast-supported coverage separately.

Run greedy, random/short-search and the strongest suitable public solver under the intended budget. If a cheap control meets the proposed acceptance criterion, stop that design and record the failed source/instance and a reason to revisit it. Use published scores only when they refer to the same model and objective. Distinguish a feasible solution, a best-known result and a proven bound.

Fix the model, constraints, observations, budget and success criterion before measurement. Use one independent evaluator for the reference, a reasonable alternative, the strongest cheap baseline and an empty submission. Require cheap controls to fail the full aggregation rule and an independent reasonable implementation to pass with measured margin; aim for at least 2% or 10 objective units where meaningful, and explain any different margin. For each instance retain feasibility, objective, time and pass status; apply the task-level aggregation to every method. Retain every result and failure.

Assess the whole scientific method, including modelling and derivative construction. Solver runtime alone measures only part of the work. Reusable-method claims require a frozen independent evaluation set.

## Build the task

Choose a fixed-instance solution when the instances are fixed and publicly available; choose a solver when new-instance performance is part of the task. Freeze held-out instances before measuring a solver. Set the instance count by structural range and total runtime, rather than a fixed number. Choose the deliverable that fits the problem: a solution, solver, policy or certificate. State inputs, units, available observations, resource limits, objective direction, numerical tolerances and the task-level aggregation. When using per-instance gates, calibrate them from compatible published results or measured reference and starter scores. State the gate rule publicly, keep specific values in the trusted verifier if the task design requires it, and check independent-solution headroom. Let the solver choose its method.

Keep scoring independent of submitted claims and protect hidden evaluation state. Accept every solution satisfying the public scientific criteria. Run the actual shipping entry points and the checks below. Confirm the agent image copies public input data and the verifier image copies every scoring dependency and /tests/test.sh.

## Deliver and continue

Deliver the source record, task statement, fixed environment, reference solution, independent evaluator, control results and one replay command. Rebuild the package from original inputs; derive README scores and gates from the actual evaluator, and rerun after every package change. Record the stage: source audit, pilot, packaged or platform verified. A saturated 2/2 rollout calls for a harder, separately calibrated revision before counting difficulty; consider a stronger starter, a justified tighter gate, larger instances or a different scientific objective. Keep at most two active reviews, one batch per fresh folder, and stop submitting when shared review capacity is exhausted.

Advance candidates supported by scientific and baseline evidence. For the rest, save the decisive evidence and choose the next source. Store progress and individual incidents in the handoff directory. Current source candidates include MIPLIB 2017, JSPLIB/PSPLIB, BPPLIB, ISPD/ICCAD and unused QOBLIB families; screen each anew. Preserve the rejection reasons for SteinLib, TSPLIB, QAPLIB, QOBLIB network/topology/market-split and PGLib OPF before reopening them. Consult the [historical workflow](https://github.com/liuxingtong/tbsdata-ideation-skill/blob/main/_archive/lane-workflows/cf-ideation-bench.md) when maintaining an old package.

## Acceptance and packaging checks

- Record source URL, version, licence, hashes and scientific identity. Separate measured data, generated inputs and modelling assumptions. Count sources, supported capabilities and instances separately.
- State inputs and units, objective, constraints, observations, budget, tolerances, deliverable and score aggregation. For reusable methods, freeze evaluation instances and sampling rules before measurement.
- Validate IDs, dimensions, types, uniqueness and finite values. Recompute constraints and objective in an independent evaluator. Accept every answer meeting the stated criterion.
- Keep hidden truth, reference code and authoring files outside the contestant image. Limit submitted-program resources and output size. Keep scoring output writable only by the verifier.
- Replay reference, independent alternative, cheap control, empty, malformed, forged and timed-out submissions through the shipped entry points. Include /tests/test.sh and every scoring dependency in the verifier image.
- Provide instruction, README with Difficulty, Reference solution, Verification and Provenance, fixed dependencies, inputs, reference, verifier, controls and one replay command. Match task duration, schema and resources.
- Run format, oracle-nop, ngrams and rubrics. Inspect final attempts, rubric details, version hashes and rollout results. Save receipts and the next decision with the source record.
