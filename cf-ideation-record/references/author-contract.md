# Shared scientific optimisation author contract

B sources papers, C real records, D open benchmarks, and E upstream optimisation issues. All lanes create scientific optimisation tasks. Group related variants by their underlying scientific source.

## Source and scientific contract

Record the original source, version, licence, input hashes and scientific problem. Distinguish measurements, author-generated inputs and modelling assumptions. Use and distribute material according to its licence.

Specify inputs and units, objective, constraints, observations, time/query/resource budgets, deliverable, numerical tolerances and score aggregation. Choose a solution, solver, policy or certificate to fit the problem. Complete public formulas and known optimal values are compatible with substantive work.

For reusable methods, freeze independent evaluation instances and sampling rules before measurement. Split training and evaluation by scientific source. A static task may expose its full instance and claim only that instance.

## Pilot and acceptance

Verify the forward model and the effect of its scientific constraints. Through the actual scoring entry point, compare the reference, an independent reasonable alternative, the strongest cheap method and an empty submission under the same aggregation rule. Include suitable simple rules, short searches and public solvers. Retain all instances, repetitions, costs and failures.

Evaluate modelling and method construction as well as runtime. Reference and independent alternatives should meet the scientific criterion; cheap controls and empty submissions should fall short. Establish the criterion from the scientific problem and measured evidence. If cheap controls meet it, preserve that evidence and reassess the task design in a separately frozen experiment.

Accept every answer satisfying the public criteria. Verify certificate validity and coverage rather than matching an author's construction.

## Independent verification

Validate exact IDs, counts, uniqueness, types, dimensions and finite values before scoring. Recompute constraints, objectives and certificates in a trusted evaluator. Prefer structured deliverables when they suffice.

Keep hidden state and retained truth in a trusted parent process or isolated service. Expose the documented observation protocol and enforce query, domain and resource limits there. Keep scoring outputs writable only by the evaluator.

For submitted programs, verify production user, filesystem, process and output-permission boundaries. A same-user local replay establishes protocol behaviour only. Bound input/output size, memory, CPU, wall time and recursive structures. Report timeouts and malformed outputs as failures; use real timestamps in CTRF reports.

Replay the shipping entry points with reference, alternative, cheap, empty, malformed, forged and timed-out submissions, including attempts to read hidden state.

## Package and platform

Provide instruction, README (Difficulty, Reference solution, Verification, Provenance), fixed dependencies, offline inputs, reference and grading entry points, and author evidence. Keep reference code, authoring files and hidden labels outside the contestant image. A packaged test image includes /tests/test.sh and its scoring dependencies.

Use the current Harbor task schema, expert_time_estimate_hours and explicit resources. Match the stated task duration to agent timeout. Follow AGENTS.md for non-root agents, independent verifier environments and artifact transfer.

Validate each new deliverable through its real evaluator and controls. Keep source hashes, generated packages and receipts version-aligned. Run all four platform checks: format, oracle-nop, ngrams, rubrics. Use the platform's fixed model/harness settings and inspect final attempts and rubric details. Verify rollout separately and keep active submission folders intact.

## Handoff and maintenance

Retain source identity, assumptions, contract, frozen inputs, replay command, all control scores/timings, verification counterexamples, conclusion and next step. Distinguish source_verified, pilot, hold, packaged and platform_passed. Measure training gains with a fixed model/evaluation version and source-separated ablations.

Follow [skill maintenance principles](https://github.com/liuxingtong/TB-Science-idea-generation/blob/main/skills/MAINTENANCE.md): keep execution text in English, centralise shared rules, replace superseded instructions, and place historical incidents in references or handoff records.
