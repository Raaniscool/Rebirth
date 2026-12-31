# 22 — MECH-1 Prior-Art Audit and Controlled Experiment Protocol

**Research session:** 10  
**Date:** 2026-12-30  
**Status:** Research protocol revision. Not preregistered, not implemented, and not approval for the full Structural Learning AI.  
**Supersedes:** The initial design choices in document 21 where this protocol is more specific.

## 1. Executive decision

MECH-1 remains the right next falsification experiment for Structural Learning, but document 21 was not yet specific enough to justify implementation. This session tightens the research question, clarifies the baseline landscape, separates concept invention from active experiment selection, and adds controls for hidden benchmark alignment.

The central question is:

> Can a learner invent an executable relational abstraction from experience in one environment, identify how that abstraction corresponds to a new environment's local mechanisms, reuse it to reduce learning cost, and add a necessary guard when the reused abstraction is not sufficient?

This is narrower and more testable than asking whether the system can "learn concepts" generally.

**Current recommendation:** use a small typed relational-program language as the first transparent test representation, but do not decide that it is the final Structural Learning architecture. Compare it with a non-invention relational learner and a trace/program-library learner. Treat active querying as a separate experimental factor.

**What remains unapproved:** full Structural Learning AI, a general-purpose trainer, natural-language learning, and claims of open-ended concept discovery.

## 2. Prior-art audit: what is already known

The literature makes it clear that the ingredients in MECH-1 are not individually new. The experiment must compare against them and avoid presenting a combination of known ideas as a new architecture.

### 2.1 Relational action-model learning

**IRALe** learns relational action rules from observed state/action/state transitions. Its model is revised when an action produces an effect that contradicts the current rules. The integrated agent actively chooses actions intended to expose missing or incorrect model coverage. This is a close baseline for online relational mechanism learning and counterexample-driven revision. [R111]

**OHCAM** is a 2026 arXiv preprint dated August 31, 2026. It learns action models with conditional and quantified effects. It maintains hypotheses, expands the hypothesis space when simpler models fail, and plans informative actions using disagreement among plausible hypotheses. The paper reports tests in six planning domains and two robot tasks. It is especially important because it overlaps with MECH-0's active disagreement idea and with MECH-1's conditional-rule target. It must be cited as a preprint, not treated as settled consensus. [R113]

**Implication:** active experiment selection and online action-rule revision cannot be treated as Rebirth novelties. MECH-1 has to show something beyond a better action model: explicit invention and verified cross-domain reuse of an intermediate mechanism.

### 2.2 Inductive logic programming and predicate invention

Inductive logic programming (ILP) learns relations and logic programs from examples plus background knowledge. Its language and background knowledge are powerful inductive biases: they determine which rules and abstractions are even expressible. The ILP review specifically discusses recursive learning, predicate invention, and the open difficulty of deciding when to invent a predicate, how many arguments it needs, and what types those arguments should have. [R05]

**Popper** uses a generate, test, and constrain loop. Failed candidate programs produce constraints that prune later search. It supports recursive programs, but the published Popper system does **not** itself support predicate invention. The experiment must distinguish a Popper configuration without predicate invention from a genuine predicate-invention method. [R117]

**POPPI** explicitly extends learning-from-failures ILP with predicate invention, using answer-set programming to search for invented predicates. It is a particularly important direct comparison for MECH-1 because it tests whether an automatically invented helper predicate can improve program learning. [R118]

**Metagol / meta-interpretive learning** uses metarules, or higher-order program templates, to restrict the space of learnable programs. It can learn recursive programs and invented predicates, but the metarules are a major human-provided bias. A Rebirth comparison must publish the metarules and cannot quietly give the learner a chain template that is identical to the answer. [R05]

**Implication:** an invented predicate is not automatically evidence of a new capability. We must report the primitive vocabulary, type declarations, allowed arities, recursion, metarules, background knowledge, and search constraints. We must test whether the invented predicate actually helps on a later domain.

### 2.3 Program-library learning

**Stitch** finds reusable function abstractions from an existing corpus of programs in a domain-specific language, then rewrites programs to use the learned library. Its published evaluations show that this can be done efficiently at useful scale. However, Stitch's input is a corpus of programs, not raw environment observations. It is therefore a useful trace/program-library baseline only after we define a fair way to turn the systems' experience into equivalent programs. It is not a substitute for an online environment learner. [R119]

**DreamCoder** grows a symbolic domain-specific language of abstractions while using neural networks to guide program search. This is important prior art for cumulative, compositional concept libraries, but its neural search policy disqualifies it as a direct implementation of the strictly non-neural Structural Learning core. [R25]

**Implication:** library compression and reusable abstractions are established ideas. MECH-1 must measure held-out task usefulness, not just shorter programs or a larger library.

### 2.4 Cross-domain transfer and analogy

**TRAMP** transfers action-model knowledge from source domains into a target domain using mappings between predicates and actions, then uses target observations to fit the target model. It is a direct transfer baseline. The cost and quality of the mapping are part of the method and must be counted. [R116]

**Domain Transfer via Analogy (DTA)** uses analogies between worked examples and domain theories to construct cross-domain mappings. Follow-up work studies persistent mappings that are refined and reused across domains, and analyzes transfer failures. This is close prior art for learning structural correspondences rather than copying surface labels. [R120]

**Implication:** MECH-1 must not supply free predicate mappings to its own learner while charging competing methods for mapping. It must separately report the cost of discovering which local relations in a new domain play the roles needed by the learned abstraction.

### 2.5 Prior-art boundary

The following are already established research areas, not Rebirth inventions:

- active learning of relational action models;
- online revision from counterexamples;
- recursive logic-program learning;
- predicate invention in ILP;
- compositional program-library learning;
- transfer of action models between domains;
- analogical mapping between domains.

The remaining empirical question is narrower:

**Does a particular learner discover a reusable relational mechanism from interaction, map it to a new domain without being handed the mapping, and use it selectively enough to reduce total learning cost against strong symbolic baselines?**

A positive MECH-1 result would support that specific mechanism and benchmark only. It would not establish a new general AI architecture.

## 3. Operational definitions

These definitions must be fixed before implementation.

### 3.1 Invented concept

A concept counts as invented only when all of the following hold:

1. Its predicate or procedure name and definition were not supplied by the trainer.
2. Its definition is executable and can be called by another learned rule.
3. Its argument count and typed argument roles were not simply copied from a hidden answer template.
4. The learner can show which observations support it and which counterexamples constrain it.
5. Removing or disabling it changes later predictions, transfer, or experiment efficiency in a measurable way.

A newly named wrapper around a supplied connectivity/path fact does not count.

### 3.2 Reuse

A concept counts as reused when the target-domain model actually calls the stored abstraction, or a demonstrably equivalent parameterized abstraction, in its prediction or execution trace.

Merely keeping a source-domain rule in memory, or producing the same final answer independently, does not count as evidence of reuse.

### 3.3 Transfer

Transfer must reduce target-domain learning cost against a matched fresh learner, after measuring the source-domain cost too.

Report both:

- **Marginal target cost:** target interactions after source learning has completed.
- **Cumulative cost:** source plus target interactions, resets, computation, mapping, and memory.

### 3.4 Selective transfer

Selective transfer means the learner reuses the useful part of the abstraction but does not assume that the source-domain outcome rule applies unchanged. Domain C must require an additional condition and include paired positive/negative cases with identical route structure.

## 4. Task environment: retain the three domains, but tighten the generators

The electrical, fluid, and access environments in document 21 remain useful. Their shared hidden mathematical structure is deliberately known to the experiment designers, but must not be represented as a supplied learner predicate. We are testing whether the learner can discover and reuse this structure under a declared symbolic language, not whether it can discover arbitrary abstractions from nothing.

### Domain A — Electrical network (source domain)

The learner observes objects, connection relations, switch states, actions such as changing a switch, and the distinct outcome illuminated(lamp).

The environment can vary the number of junctions, loops, parallel routes, switch locations, and irrelevant components. Some interventions should distinguish a genuinely conductive route from superficial correlations such as target colour or component count.

### Domain B — Fluid network (first transfer domain)

The learner observes reservoirs, tanks, pipe relations, valve states, actions such as changing a valve, and the distinct outcome filled(tank).

Use directed pipes and valve conditions that are not identical to the electrical switch conditions. Vary orientation, branches, cycles, dead ends, and distractor pipes. The target-domain learner must discover which local relations are relevant. A source-domain switch rule must not be blindly copied.

### Domain C — Access network (selective-transfer domain)

The learner observes people, corridors, gates, gate states, credentials or authorization facts, actions that alter gate state or access conditions, and the distinct outcome opened(door).

A valid route is necessary but not sufficient. The person must also be authorized. Include pairs with identical route structure but different authorization facts. This exposes false-positive transfer directly.

### 4.1 Variability required within each domain

Each domain must contain multiple generated families, not one memorized graph template. Vary:

- linear chains, branching networks, loops, parallel routes, and disconnected components;
- number and arrangement of objects;
- irrelevant components and nuisance features;
- which component must be intervened upon;
- local state conditions and directionality where appropriate;
- object identifiers and the order in which facts are presented.

A locked topology family must remain unseen until the representation and learning procedure have been frozen.

### 4.2 Hide surface shortcuts without making the task impossible

Use a common machine-readable fact/action interface, but do not provide a shared semantic relation such as edge, eligible_link, route, or reachable.

Domain-local predicate names should be distinct. For a stronger symbol-control condition, independently randomize opaque predicate identifiers and object identifiers by domain and seed. The learner must infer correspondences from relational structure and intervention outcomes rather than from names such as wire, pipe, or gate.

Keep natural-language descriptions out of the first symbolic experiment. Language cues would create a second problem and make it hard to tell whether transfer came from structure or words.

### 4.3 What the environment may expose

The learner may receive typed object tokens, domain-local facts, its chosen action, the resulting observation, and the cost of the action.

It may not receive hidden generator rules, source code, precomputed routes, generic connectivity predicates, a supplied cross-domain mapping, or locked-test labels.

The trainer and learner must be separate processes. The trainer owns ground truth and provides observations only through a documented interface.

## 5. Two-stage experimental design

A central correction to document 21 is to separate representation learning from active experiment selection.

### Stage A — Matched-evidence concept-invention test

All learning systems receive the same source-domain observations and the same target-domain evidence stream. They do not choose their own queries in this stage.

This tests whether a system can form an explicit reusable concept and whether that concept helps transfer, without allowing a superior query policy to explain the result.

Run at least these conditions:

1. **Fresh learner:** no source-domain data or source concept library.
2. **Episode replay:** source experiences are retained, but no explicit invented abstraction is carried over.
3. **Direct relational learner:** learns a separate target rule without an invented reusable predicate.
4. **Predicate-invention learner:** can construct helper predicates and store them in a library.
5. **Oracle-abstraction diagnostic:** receives the intended intermediate abstraction or the correct mapping. This is an upper bound, never a fair competing learner.

The same facts, labels, and action-transition records must be available to all compatible systems. If a published baseline needs a different formal input, document the adapter and its information content.

### Stage B — Interactive sample-efficiency test

After Stage A, test interactive learning with actual environment actions.

For compatible learner implementations, vary query selection independently:

- **Passive:** choose from the permitted action/query set without using current model disagreement.
- **Active:** choose actions using the learner's current uncertainty or hypothesis disagreement.

Use matched starting conditions, the same action/query budget, and the same allowed environment interface. Charge for setup, movement, resets, and multi-step actions. No learner may receive free arbitrary-state queries.

The core comparison is a factorial analysis of **representation/invention capability × acquisition strategy**. This reveals whether transfer comes from the invented abstraction, active querying, or their interaction.

IRALe and OHCAM already include active-learning mechanisms, so their native strategies should be reported as such. Do not describe a simplified imitation as the published method. Also report passive-compatible variants where their algorithms can be separated cleanly.

## 6. Required baseline matrix

| Baseline | Role in MECH-1 | Important limitation or control |
|---|---|---|
| Fresh learner | Measures target learning without source knowledge | Must receive the same target evidence budget |
| Episode replay | Tests whether retaining examples alone explains transfer | No explicit reusable concept library |
| Direct relational learner | Tests learning separate rules without predicate invention | Keep the core language and evidence comparable |
| Popper-style ILP | Strong recursive rule-learning baseline | Publish background knowledge and hypothesis constraints; Popper alone should not be mislabeled as a predicate-invention method |
| POPPI or another explicit PI system | Direct predicate-invention baseline | Publish allowed invented arities, types, and search settings |
| IRALe-style action-model learner | Online relational rule revision from action outcomes | Match state/action interface; preserve distinctions from predicate invention |
| OHCAM | Current close baseline for conditional/quantified action learning and active exploration | 2026 preprint; reproduce or match the method carefully |
| TRAMP-style transfer | Tests source-to-target action-model transfer | Count mapping construction and source training |
| DTA-style analogy | Tests structural mapping and persistent correspondences | Count analogy examples and mapping cost |
| Stitch-style library learner | Tests abstraction from solved program/trace corpora | Only compare after defining equivalent program inputs; it is not a raw-observation learner |
| Oracle abstraction/mapping | Diagnostic upper bound | Never present as a learned baseline |

### 6.1 Reproduction honesty

A method counts as a reproduction only if its published algorithm, assumptions, and relevant implementation details are followed. A hand-built learner inspired by IRALe, OHCAM, TRAMP, DTA, POPPI, or Stitch must be labeled an inspired approximation, not the original system.

Before claiming a baseline comparison, record:

- source code and version used, if available;
- exact representation adapter;
- assumptions the task satisfies or violates;
- missing features;
- action/query and compute budgets;
- any changes made to make the baseline run.

If a fair reproduction is infeasible, report it as an unimplemented comparison and do not invent substitute results.

## 7. Representation candidates: keep the choice open, but narrow the first test

### Candidate A — Typed relational rules with predicate invention

Use a small Datalog-style or Horn-clause language with typed variables, explicit rule bodies, safe recursion, and executable predictions. The learner may invent auxiliary predicates and store them in a library.

This is the strongest first research candidate because definitions are inspectable and it directly connects to ILP and action-model prior art. But it has a serious bias risk: if we supply a chain/recursion metarule that already matches the task, we may simply be selecting a known solution shape.

Therefore compare at least two hypothesis-language settings:

- a conservative language that learns direct relational rules but cannot invent reusable predicates;
- a predicate-invention language with declared limits on invented predicate count, arity, types, recursion, and clause length.

The language must not include the target abstraction by name or as a precomputed fact.

### Candidate B — Executable procedure or trace abstraction

Represent solved behavior as executable procedures or structured traces, then search for repeated subprocedures that can be parameterized and reused. Stitch is a relevant prior-art baseline when programs are available.

The hard question is how a procedure learned in one domain is parameterized over local domain relations. If the trainer provides that parameter mapping, charge and label it as oracle assistance.

### What not to decide yet

Do not pick a final Structural Learning representation based only on which toy-language implementation is easiest. MECH-1 should compare the capability and inductive-bias consequences of the language choices, not just implementation speed.

## 8. Cross-domain mapping is a separate measured capability

A source predicate such as a switch relation cannot simply be renamed to a target predicate such as a valve relation and called transfer. The system needs a mapping process.

Record:

1. which source predicates and argument roles the abstraction depends on;
2. which target predicates it proposes as corresponding roles;
3. what observations or interventions support each proposed correspondence;
4. uncertainty or competing mappings;
5. whether the mapping is reused, revised, or rejected after counterexamples.

Run two mapping conditions:

- **Learned mapping:** the learner infers correspondences from observations and interventions. This is the main result.
- **Oracle mapping:** the correct correspondence is supplied to diagnose whether failure comes from concept invention or mapping. This is diagnostic only.

Report mapping data and compute as part of target cost. A learned predicate that transfers only when the experiment author gives it the correct mapping has not solved the full transfer problem.

## 9. Measurements and causal checks

### Primary outcomes

- held-out target accuracy on new object identities and topology families;
- target interactions required to reach a predeclared accuracy threshold;
- cumulative source-plus-target cost;
- false-positive transfer on Domain C cases where authorization is absent;
- verified use of the invented abstraction in target rules or execution traces.

### Secondary outcomes

- description length and count of retained concepts;
- target mapping accuracy and mapping cost;
- number of concepts revised or discarded;
- source-domain retention after transfer;
- recovery after a hidden rule changes;
- runtime, peak memory, search nodes, and storage;
- amortization: how many target domains are needed before source-concept learning pays for itself.

### Critical ablations

1. **Remove the invented concept after source training.** If target performance is unchanged, the claimed concept was not doing useful work.
2. **Disable cross-domain mapping.** This measures how much performance depends on mapping.
3. **Supply the oracle mapping.** This separates invention failure from mapping failure.
4. **Disable recursion.** This checks whether generalization depends on a supplied recursive operator.
5. **Remove nuisance features.** This verifies that early correlations were not driving the learned rule.
6. **Remove authorization facts or flip them.** This tests whether Domain C's additional condition is actually represented.
7. **Change one local rule after learning.** Measure whether the learner revises the affected mechanism without damaging unrelated concepts.

For each run, retain the learned rules, mappings, counterexamples, action history, and execution traces. Accuracy without inspectable evidence is insufficient for a claim about concept invention.

## 10. Statistical and fairness protocol

Do not choose final numerical pass/fail thresholds from the MECH-0 result. MECH-0 used a fixed 48-hypothesis grammar with the correct rule guaranteed to be present; its large active-learning advantage does not predict MECH-1's effect size.

Use an exploratory calibration stage on development generators. Estimate variance, compare the most important paired conditions, and choose the confirmatory seed count using a documented power or precision calculation. Then freeze:

- generator versions and seed lists;
- the candidate languages and their limits;
- baseline implementations and adapters;
- primary metrics and the accuracy threshold;
- exclusion rules and failure handling;
- statistical tests and confidence-interval procedure.

Use paired seeds and matched task instances. Report effect sizes and confidence intervals, not just whether a significance threshold was crossed. Correct for multiple primary comparisons or reduce the number of primary claims. Keep the locked test generators inaccessible to the learner and do not tune against them.

A result must include both marginal and cumulative costs. A transfer method that uses fewer target queries but substantially more source training may not be more efficient overall.

## 11. Main failure modes and what they would mean

| Failure | Interpretation |
|---|---|
| Predicate invention improves source fit but not target transfer | The invented concepts may be domain-specific or overfit |
| Transfer works only with oracle mappings | Concept may be reusable, but mapping discovery remains unsolved |
| Episode replay matches the concept-library learner | Explicit abstraction may add no measurable benefit |
| Direct relational learning matches predicate invention | Predicate invention may be unnecessary for this task |
| Active querying explains all gains | The transfer claim is unsupported even if exploration is useful |
| Domain C produces many unauthorized positive predictions | The learner overgeneralizes the source mechanism |
| Transfer disappears on new topology families | The learner memorized benchmark structure |
| Removing the concept has no effect | The concept was decorative rather than causally useful |
| No system learns within fair budgets | The task or candidate representation may be too difficult; revise only using development evidence |

Negative results are useful. They can show that the proposed mechanism is not worth implementing or that the experiment accidentally tests a different skill.

## 12. What this experiment can and cannot establish

A successful MECH-1 result could support the claim that, under a declared relational representation and these generated environments, a learner can invent an executable abstraction and use it to reduce later learning cost while adapting to an extra condition.

It would not establish:

- general intelligence or human-like understanding;
- unrestricted concept invention;
- transfer to arbitrary unrelated domains;
- a novel learning paradigm without comparison to ILP and program synthesis;
- a complete Structural Learning architecture.

The current tasks are all network-like. Even a strong result would establish a relational mechanism-transfer capability in this benchmark family. A later independent test in a non-network domain would be needed before broadening that claim.

## 13. Session 10 decision and next research

**Decision 1:** Keep the three-domain MECH-1 idea, but treat it as a controlled relational mechanism-transfer benchmark, not a general test of intelligence.

**Decision 2:** Separate fixed-evidence concept formation from interactive active querying. This is required to interpret results.

**Decision 3:** Put typed relational predicate invention at the front of the representation comparison, with direct relational learning as the control and program/trace abstraction as a competing route. Do not finalize the Structural Learning architecture yet.

**Decision 4:** Include POPPI or another genuine predicate-invention baseline, not just a generic ILP baseline. Include IRALe and OHCAM as action-model baselines, TRAMP and DTA as transfer/mapping baselines, and Stitch as an offline trace/program-library comparison where input assumptions can be matched.

**Decision 5:** Do not code MECH-1 until the learner's predicate-invention language, parameterized concept representation, mapping interface, action-cost model, and baseline reproduction feasibility are specified.

### Original next-session recommendation (completed by documents 23–24)

The following Session 11 recommendation was completed in documents 23 and 24. Those later documents supersede this section's open-item list and readiness assessment. The current next step is Session 13: review the technical-spike design and validate candidate-space fairness before writing the small simulator.

Session 11 produced the initial candidate DSL and environment API in document 23. Session 12 specified the first environment proposal in document 24. Session 13 audited and corrected both in document 25. The next step is the Session 14 technical spike. The original Session 11 checklist was:

- exact fact, action, and transition records;
- how invented predicates receive argument roles and types;
- how an abstraction is parameterized over domain-local relations;
- whether recursion is learned, supplied as a search operator, or compared as an ablation;
- how a candidate rule is executed and challenged by counterexamples;
- exact trainer/learner separation and charged action costs.

Only after that specification is independently reviewed should a narrow MECH-1 simulator be built. Full Structural Learning AI remains unapproved.
