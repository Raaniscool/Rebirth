# 21 — Cross-Domain Concept Invention and Reuse: MECH-1 Research Design

**Date:** 2026-12-30  
**Status:** Initial research design, superseded in design detail by document 22. Not preregistered and not an implementation approval.  
**Depends on:** MECH-0 documents 19–20.

## 1. Why MECH-1 is needed

MECH-0 tested whether active disagreement-based querying helps select the correct model from a fixed set of 48 candidates. The result was strong in that narrow setup, but the learner did not invent the recursive operator, the true hypothesis was guaranteed to be present, and the test domain used a type-invariant hypothesis language.

The next Structural Learning question should be closer to the intended capability:

**Can a system discover a useful intermediate concept in one environment, preserve it as part of its own knowledge, and reuse it in a different environment with different surface relations and outcomes, while learning when that concept is not sufficient?**

This tests three separate abilities:
1. **Concept formation:** create an explicit reusable predicate or procedure that was not supplied as an input primitive.
2. **Concept transfer:** use that learned structure in a second task family with different low-level vocabulary and object types.
3. **Selective transfer:** avoid treating the reused concept as a complete explanation when a new domain has an additional condition.

The goal is not simply to solve another graph task. The learner must create and reuse an intermediate representation, and its internal rule trace must show that reuse occurred.

## 2. What the literature already establishes

MECH-1 must compare against established work rather than claim the broad ideas as new.

### Relational action-model learning

IRALe learns relational action models online, revises them when observed effects contradict predictions, and selects actions intended to reach states that force model revision [R111]. OHCAM, a 2026 preprint, uses dynamic hypothesis expansion and belief-guided exploration for conditional and quantified effects, including planning actions that maximize disagreement among plausible hypotheses [R113]. These are close baselines for action/effect learning and active experiment choice.

### Predicate invention and recursive logic programs

Inductive logic programming (ILP) learns relational rules and has established methods for recursion and predicate invention. The ILP review explains both the ability to learn recursive logic programs and the difficulty of search, including how much the supplied background knowledge and hypothesis language can predetermine what can be learned [R05]. Therefore, a Rebirth experiment must state exactly which primitive predicates, metarules, type declarations, and recursion facilities are given.

### Program and library learning

Stitch and related library-learning methods find reusable program abstractions in a corpus of programs, while DreamCoder iteratively grows a domain-specific language of abstractions [R24], [R25]. DreamCoder includes a neural search policy, so it is not a direct implementation candidate for the non-neural Structural Learning core. It remains useful prior art for the idea of accumulating a reusable symbolic library. Stitch and trace-based approaches are possible non-neural comparison points, but their DSL and input-program assumptions must be matched carefully.

### Cross-domain transfer of action models

TRAMP learns an action model in a target domain by transferring information from source-domain models, mapping predicates and actions between domains, and using target-domain examples to fit the target model [R116]. This is directly relevant. A source-domain model can help reduce target-domain data needs, but the mapping itself is a learned or engineered capability whose data and compute costs must be counted.

**Consequence:** Rebirth cannot claim that active relational rule learning, predicate invention, reusable program libraries, or cross-domain action-model transfer are new. The empirical question is whether a particular explicit mechanism-learning process can discover reusable latent relations and transfer them selectively under controlled budgets.

## 3. Proposed task families

Use three small deterministic environments with different low-level relations and different observable outcomes. The task generator should not expose generic predicates named `reachable`, `connected`, `powered`, `passable`, or `flowing`.

### Domain A — Electrical network

Primitive facts include:
- battery and lamp object types;
- wire relations between connection points;
- switch relations between connection points;
- switch state facts, such as closed or open;
- the observed outcome predicate `illuminated(lamp)`.

A lamp illuminates when the source can influence it through the hidden electrical transfer conditions. A switch link is traversable only under its hidden state condition. The learner sees state transitions and can perform low-cost interventions such as toggling a switch.

### Domain B — Fluid network

Primitive facts use a different vocabulary and object types:
- reservoir and tank object types;
- pipe-segment relations;
- valve relations;
- valve state facts, such as open or closed;
- the distinct outcome predicate `filled(tank)`.

The fluid system uses a different valve condition from the electrical system's switch condition. The learner should not be given a direct mapping from electrical switch predicates to fluid valve predicates. It must infer enough structural correspondence from the relations and observed outcomes to reuse a higher-level mechanism if that is justified.

### Domain C — Access network with an extra condition

Primitive facts include:
- corridor relations;
- gate relations and gate state facts;
- person and door object types;
- a credential or authorization fact;
- the distinct outcome predicate `opened(door)`.

A valid route through the access network is necessary but not sufficient: the person must also be authorized. This domain tests whether the learner reuses a route-like concept without blindly transferring the entire Domain A or B outcome rule.

The three domains are deliberately related but not identical. Their outcome predicates remain distinct; the trainer must not normalize all outcomes into a shared `active(target)` label. This prevents the experiment harness from handing the learner a common target-effect abstraction.

## 4. What the learner may and may not receive

The learner may receive:
- typed objects and domain-local primitive relation names;
- current observable state facts;
- the action it chose and the resulting state;
- examples, counterexamples, and experiment costs;
- domain identity as context.

The learner must not receive:
- a precomputed path, connectivity, reachability, power, flow, or passability fact;
- a shared cross-domain predicate mapping;
- a supplied helper predicate whose definition is the intended concept;
- the hidden transition rules or generator source;
- access to validation or locked-test labels during learning.

Two representation arms should be compared rather than quietly selecting one:

**Arm 1 — Shared relational vocabulary.** Some generic structural facts are common across domains, but edge eligibility and outcome predicates differ. This tests whether the learner can invent useful intermediate conditions and reuse them compositionally.

**Arm 2 — Domain-local vocabulary.** Relations and state predicates use distinct domain-specific names, and no common edge predicate is provided. A mapping must be inferred from examples and structure. This is harder and should be attempted only after Arm 1 is understood. Do not conflate learning a reusable mechanism with solving arbitrary symbol alignment.

The trainer and learner must be separate programs. The trainer has the hidden rules; the learner receives only observations through the environment interface.

## 5. Experimental sequence

1. **Source learning:** train on Domain A. The learner may invent auxiliary predicates and store them in an inspectable concept library.
2. **Target transfer:** expose the learner to Domain B. Compare its first target-domain predictions and query needs with a fresh learner.
3. **Selective transfer:** expose the learner to Domain C, where the reused route concept is useful but an additional authorization condition is required.
4. **Novel layouts:** evaluate all systems on unseen network sizes, longer chains, node relabelings, and counterfactual near-misses.
5. **Revision:** change one hidden condition after the learner has acquired a concept. Measure whether it revises only the affected definition or corrupts unrelated knowledge.

The first version should be deterministic. Noise, multiple simultaneous sources, stochastic effects, and natural-language input should be deferred until the symbolic transfer claim is understood.

## 6. Required comparison systems

At minimum, compare:

| System | What it tests |
|---|---|
| Fresh learner | Learns each target domain without source-domain knowledge |
| Episode replay | Retains source episodes but has no explicit invented concept library |
| Lookup/memorization | Stores exact cases; establishes a non-generalizing floor |
| Direct rule learner | Learns separate domain rules without a shared intermediate predicate |
| Predicate-invention learner | May invent explicit relational helper predicates under a declared logic language |
| Action-model learner | IRALe-style online relational model revision, with active exploration where feasible |
| Transfer baseline | TRAMP-style source-to-target predicate/action mapping and model transfer |
| Library learner | Finds reusable procedural structure from solved traces/programs |
| Oracle-abstraction upper bound | Receives the correct shared intermediate concept; measures the value of perfect reuse, not a fair competing learner |

Every baseline must receive the same environment access and interaction budget. Where a published system cannot be reproduced or matched fairly, document the gap and do not present a hand-built approximation as the published algorithm.

## 7. Fair accounting

Transfer systems have already spent effort learning the source domain. Report both:

- **Marginal target cost:** the number of target-domain queries after the source model is available.
- **Cumulative cost:** all source-domain and target-domain actions, resets, computation, and memory required to achieve the combined task set.

A transferred learner should not be declared more efficient merely because the source training cost was hidden. Report how many later tasks are needed before the initial concept-learning cost is amortized.

Pair seeds and task instances across systems. Give methods matched limits for oracle interactions, action steps, search nodes, runtime, and memory. Include a random action-selection baseline as well as an active one. Charge for resets and setup actions; do not allow free arbitrary-state queries.

## 8. Measurements

Primary:
- target-domain queries required to reach a preregistered accuracy threshold;
- cumulative interaction cost across source and target domains;
- held-out accuracy on new topologies and object identities;
- false-positive transfer when the source concept is insufficient;
- frequency with which the invented predicate is actually used in a target-domain explanation or execution trace.

Secondary:
- size and description length of the concept library;
- number of invented predicates that are retained, revised, or discarded;
- time to recover after a rule changes;
- source-domain retention after transfer;
- runtime, peak memory, and search effort;
- number of examples needed when a new domain is added.

Accuracy alone is not enough. A direct rule learner may match the output without inventing or reusing a reusable concept. Inspect the learned definitions and execution traces to verify the claimed mechanism.

## 9. Leakage and overgeneralization controls

- Use separate generators for source learning, target queries, validation, and locked tests.
- Randomize object identifiers and graph layouts; never reuse exact cases across splits.
- Keep target-domain outcomes distinct; do not normalize them into one hidden shared label.
- Add nuisance features that correlate with outcomes during early observations but are irrelevant to the true rule.
- In Domain C, include both valid and invalid authorization cases with identical route structure.
- Include cases where the same route-like structure is present but the domain-specific edge condition differs.
- Freeze the task generator and candidate language before the confirmatory run.
- Lock at least one environment family until the representation and learning algorithm are frozen.

A major failure mode is accidental leakage: if every domain uses the same generic edge predicate, the same state labels, and the same output predicate, the experiment may merely reward a shared data schema. The harder domain-local vocabulary arm is designed to expose that issue.

## 10. Tentative success criteria

Do not preregister numbers until the exact representation, task generator, and baselines are implemented and independently tested. The proposed criteria to consider are:

- the predicate-invention learner reaches the target threshold using materially fewer target-domain queries than the fresh learner;
- cumulative multi-domain cost is reported and does not conceal the source-training overhead;
- the reused concept is visibly present in target-domain rules or execution traces;
- the additional authorization guard in Domain C is learned without a large false-positive transfer penalty;
- transfer persists on unseen graph layouts and object names;
- the learner can revise a concept after a domain rule changes without losing unrelated knowledge.

A result that only beats lookup is insufficient. The strongest comparison is against a well-matched relational ILP/action-model learner and a program-library learner.

## 11. Decision and next work

MECH-1 should not be coded until the team chooses the first representation arm and defines the actual action interface and costs. The design now identifies the right research target, but the candidate language, predicate-invention procedure, structural mapping method, and baselines remain unresolved.

**Current Structural Learning decision:** MECH-0 supports active query selection inside its fixed grammar. The next serious test should focus on cross-domain concept invention and selective reuse. Action-model learning, ILP predicate invention, library learning, and transfer learning are mandatory prior-art baselines.

**Full implementation status:** unchanged. Structural Learning AI remains unapproved. This is a proposed falsification experiment, not a new architecture claim.
