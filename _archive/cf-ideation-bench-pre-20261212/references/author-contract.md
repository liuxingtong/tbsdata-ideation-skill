# Shared scientific optimisation author contract

B sources papers, C real records, D open benchmarks, and E upstream optimisation issues. All lanes create scientific optimisation tasks. Group related variants by their underlying scientific source.

## Capability-led sourcing

Use one capability map across all lanes: K known-model optimisation; Q experiment selection with limited noisy observations; L joint identification and control; R coupled resource decisions; P independently checkable correctness or optimality certificates. These are search labels, not evidence of coverage. Relate a proposed capability to the relevant TBScience family without copying benchmark tasks, solutions or instances.

Before deep reading, query the shared source lookup and underlying-source aliases, then check the registry and rejection cache. The production ledger alone omits held sources recorded in condition cards; a cache miss is not proof of novelty. Choose an uncovered capability and inspect at most three candidates per batch using abstracts, metadata, README and licence; deepen at most one candidate in that batch. Store raw responses in evidence files and show only fields needed for the current decision, rather than full repository trees, HTML or logs. Write one eight-line condition card per source:

1. Identity: original URL, version, licence, underlying scientific source ID and lane.
2. Capability: gap, closest existing task, and the additional reasoning step required.
3. Known: supplied model, inputs and scientific structure.
4. Unknown: quantities or mechanisms the solver must infer.
5. Access: available observations, actions and feedback.
6. Native limits: source-backed uncertainty, coupling and resource limits, with evidence location.
7. Acceptance: deliverable, independent truth/evaluator and public scientific criterion.
8. Contrast: method ignoring the new structure, expected loss, cheapest decisive experiment and stopping condition.

Mark unavailable fields unknown. Advance only when the source supports the claimed conditions and a plausible independent evaluation. Read methods or retrieve a small data sample next; acquire full inputs only after the decisive pilot needs them. Record changed evidence, URLs, hashes, rejection reason, revisit trigger and bytes/pages read; reopen a rejected source when new evidence addresses its blocker. Reading volume is a cost proxy; claim token savings only with measured token usage.

For each claimed added capability, score a control that ignores the relevant structure under the same information and budget. Classify methods by the information and scientific reasoning they use: a short physics-aware method is not an ignoring-physics control. Record proposed, pilot-tested and contrast-supported coverage separately. Parameter changes create instances; changed information, exploitable structure or native limits may change methods and require experimental confirmation. Noise or query limits added without scientific support do not establish coverage. Keep existing scientifically useful K tasks while prioritising demonstrated gaps.

Maintain separate counts for unique scientific sources, supported capabilities and instances. Platform checks, model solving difficulty and training gains are separate outcomes. Borrow analysis methods from secondary literature; construct tasks from independent scientific sources.

## Source and scientific contract

Record the original source, version, licence, input hashes and scientific problem. Distinguish measurements, author-generated inputs and modelling assumptions. Use and distribute material according to its licence.

Specify inputs and units, objective, constraints, observations, time/query/resource budgets, deliverable, numerical tolerances and score aggregation. Choose a solution, solver, policy or certificate to fit the problem. Complete public formulas and known optimal values are compatible with substantive work.

For reusable methods, freeze independent evaluation instances and sampling rules before measurement. Split training and evaluation by scientific source. A static task may expose its full instance and claim only that instance.

## Pilot and acceptance

Verify the forward model and the effect of its scientific constraints. Through the actual scoring entry point, compare the reference, an independent reasonable alternative, the strongest cheap method and an empty submission under the same aggregation rule. Include suitable simple rules, short searches and public solvers. Retain all instances, repetitions, costs and failures.

Evaluate modelling and method construction as well as runtime. Reference and independent alternatives should meet the scientific criterion; cheap controls and empty submissions should fall short. Establish the criterion from the scientific problem and measured evidence; a missing published pass score does not itself reject a source. If cheap controls meet it, preserve that evidence and reassess the task design in a separately frozen experiment. A complete public API is a control to measure, rather than an automatic rejection or evidence of sufficient expert workload.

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
