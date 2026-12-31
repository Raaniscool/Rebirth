# 23 — MECH-1 Candidate Language and Environment API

**Research session:** 11  
**Date:** 2026-12-30  
**Status:** Candidate specification; its candidate-language and interface details are audited and corrected by Session 13 document 25. Document 25 controls v1 implementation where details conflict. Not implemented, not preregistered, and not approval for the full Structural Learning AI.  
**Build target:** A small, deterministic, CPU-friendly MECH-1 falsification simulator.

## 1. Session decision

MECH-1 should begin with a **typed, positive relational rule language with optional predicate invention**. It should operate over explicit facts and state transitions, not neural layers or learned connection weights.

The language is an experimental instrument, not a claim that Structural Learning must permanently use logic programming. It is selected because:
- every learned rule can be inspected;
- execution and counterexamples are reproducible;
- direct-rule learning can be compared against predicate invention;
- recursion can be isolated as an experimental factor;
- a small finite evaluator can run on an ordinary CPU.

This choice is supported by established relational action-model learning and inductive logic programming. IRALe is a close baseline for incremental relational action-model revision. Popper is a recursive program-learning baseline but is not itself a predicate-invention system; POPPI is a distinct predicate-invention method. Rebirth must preserve those distinctions [R111], [R117], [R118].

**Important limitation:** choosing a symbolic relational language does not prove that the final Structural Learning AI should be symbolic. It gives MECH-1 a transparent way to test the specific claim of inventing and transferring executable relational abstractions.

## 2. What the experiment must prove

The experiment has three separable claims:

1. **Invention:** from source-domain evidence, the learner creates an auxiliary executable relation that was not supplied as a primitive.
2. **Mapping and reuse:** it identifies how the source concept's primitive roles correspond to a target domain's local predicates, then uses the concept in target predictions.
3. **Selective adaptation:** it retains the useful shared structure but adds a target-specific condition when the transferred concept alone is insufficient.

A system does not pass merely because its final predictions are correct. We must inspect the invented definition, its target binding, and a proof/execution trace showing that the concept causally contributed to the prediction.

## 3. Candidate relational language

### 3.1 Facts and types

A state is a finite set of ground facts. Each object has an opaque identifier and a declared type. Predicate names are domain-local.

Example source-domain observation:

```text
object(battery_7, battery)
object(junction_2, junction)
object(lamp_9, lamp)
wire(battery_7, junction_2)
wire(junction_2, lamp_9)
switch_at(switch_4, junction_2)
switch_closed(switch_4)
```

The identifiers are randomized between episodes. The learner may see types and predicate signatures, but not hidden generator rules or source code.

A predicate signature declares argument types, for example:
- `wire(connection_point, connection_point)`
- `switch_at(switch, connection_point)`
- `switch_closed(switch)`
- `illuminated(lamp)`

Signatures constrain well-typed candidate rules. They do not provide a mapping between domains.

### 3.2 Rules

A rule has a head and a conjunction of body literals:

```text
head(Variables) :- body_literal_1, body_literal_2, ...
```

Variables must be type-consistent and range-restricted: every variable in the head must occur in a positive body literal. The first experiment should use positive literals only. Do not add negation, arithmetic, function symbols, or unrestricted external calls in the initial language.

The initial evaluator uses finite, function-free Datalog-style semantics. For a finite state, positive recursive rules are evaluated to a least fixed point. This gives a clear execution meaning without requiring an unbounded procedural interpreter.

### 3.3 Invented predicates

The learner may create a fresh predicate symbol such as `concept_0/2`, choose its argument types, and propose one or more defining clauses.

An invented predicate must:
- have a declared arity and argument types;
- have a complete executable definition;
- be evaluated only from available facts and other permitted rules;
- record which observations and counterexamples influenced it;
- be removable in an ablation without changing the underlying environment data.

The system must not receive a ready-made predicate called `connected`, `reachable`, `path`, `powered`, `flowing`, or `passable`. Those are possible learned concepts or evaluator-side descriptions, not learner input primitives.

### 3.4 Rule-language conditions

Document 24 refines the first MECH-1 comparison into three implementable conditions:

| Condition | Predicate invention | Recursion | Purpose |
|---|---:|---:|---|
| D0 | No | No | Direct-rule control with bounded path unrolling |
| D1 | Yes | No | Tests whether an invented but non-recursive abstraction helps |
| D2 | Yes | Yes | Tests an invented recursive abstraction and length generalization |

The earlier four-cell factorial table is withdrawn for this specific benchmark: a recursive route concept necessarily needs an auxiliary relation in this task, so a nominal "recursion without invention" arm would not isolate a meaningful capability. Use matched search-node, memory, and runtime budgets. The direct and non-recursive conditions must be allowed enough bounded unrolling to fit the source training graphs; otherwise any loss would merely reflect an artificially weak language. Document 24 defines the exact task context and keeps this fairness check open for the technical spike.

Recursion is a declared syntax/search option, not a prewritten path rule. The learner must still discover a definition.

## 4. Parameterizing a concept across domains

This is the most important unresolved technical issue.

A source concept may depend on local predicates such as `wire` and `switch_closed`. The fluid domain instead uses `pipe_segment` and `valve_open`. Reusing the source rule requires a binding between predicate roles, not a simple renaming supplied by the experiment author.

Represent a proposed binding explicitly:

```text
PredicateBinding:
  source_predicate
  target_predicate
  argument_permutation
  type_compatibility
  evidence_transition_ids
  confidence_or_rank
  status: proposed | tested | accepted | rejected
```

The learner receives target-domain observations and may propose multiple bindings. Interventions and counterexamples can confirm, revise, or reject them. The correct binding is never exposed in the main condition.

Keep two evaluation conditions:
- **Learned mapping:** the main result; all evidence and compute used to infer mappings are charged.
- **Oracle mapping:** diagnostic upper bound only; reports whether transfer would work if alignment were solved.

The concept library should store a concept definition separately from its domain binding. This allows the same abstract structure to be tested with more than one mapping and prevents a domain-specific predicate rename from being mislabeled as general concept reuse.

The first MECH-1 version should use domain-local predicate names and opaque object IDs, while retaining machine-readable type signatures. Do not provide a shared generic edge or outcome predicate. A later, harder arm can weaken the shared type metadata if the first experiment succeeds.

## 5. Candidate execution and proof traces

Every prediction must return:
- the predicted effect or queried relation;
- whether the prediction is positive or negative under the declared finite-state semantics;
- the rule IDs and bindings used;
- the instantiated variable substitutions;
- the invented concepts used in the derivation;
- the supporting observed facts.

A prediction with no inspectable derivation is not sufficient evidence for this experiment.

The evaluator compares the predicted transition effects with the observed effects. On a mismatch, it supplies the learner with the counterexample transition. The learner may:
1. retain the rule and record uncertainty;
2. specialize or generalize an existing rule;
3. invent a helper predicate;
4. revise a concept definition;
5. reject a target-domain mapping;
6. retain competing hypotheses until more evidence is gathered.

Do not require the learner to make one irreversible choice after a single example. Preserve candidate history so we can measure revision and overfitting.

## 6. Environment API

The trainer and learner must be separate modules. The trainer owns hidden transition rules and evaluation labels. The learner sees only observations and the outcomes of actions it actually performs or is given in the fixed-evidence stage.

### 6.1 Observation record

```json
{
  "episode_id": "opaque-episode-id",
  "domain_id": "electrical",
  "step_index": 3,
  "objects": [
    {"id": "obj_17", "type": "battery"},
    {"id": "obj_28", "type": "junction"}
  ],
  "facts": [
    {"predicate": "wire", "args": ["obj_17", "obj_28"]},
    {"predicate": "switch_closed", "args": ["obj_44"]}
  ],
  "legal_actions": [
    {"name": "toggle_switch", "args": ["obj_44"]}
  ]
}
```

The example is illustrative only. Actual domain facts and actions must be defined in the generator specification. The observation must not contain a split label, hidden rule, target answer, precomputed path, or privileged feature.

### 6.2 Action and transition record

```json
{
  "action": {"name": "toggle_switch", "args": ["obj_44"]},
  "before_observation_id": "obs_003",
  "after_observation_id": "obs_004",
  "added_facts": [],
  "removed_facts": [],
  "cost": {
    "environment_steps": 1,
    "oracle_queries": 0
  }
}
```

A transition is the evidence unit for action-model learning. The before and after observations are available to the learner; the trainer's internal transition function is not.

### 6.3 Minimal environment operations

The simulator needs only these operations:

- `reset(domain, seed)` — creates a fresh episode and returns its first observation.
- `observe()` — returns the current permitted observation.
- `legal_actions()` — returns only actions currently available.
- `step(action)` — applies a legal action and returns the observed transition.
- `close()` — ends the episode and records final accounting.

Do not expose arbitrary free state queries in the main interactive condition. If a diagnostic query interface is later added, each query must have an explicit cost and be matched across learners.

### 6.4 Learner operations

The learner module should expose:

- `ingest_transition(transition)` — stores evidence and triggers the declared update procedure.
- `predict(observation, action)` — predicts effects and returns a proof trace.
- `propose_action(observation)` — selects a legal experiment/action, with a reason and predicted information value.
- `export_library()` — serializes concepts, rules, mappings, provenance, and revisions.
- `load_library(data)` — restores a prior library for transfer tests.

The environment must validate every proposed action. A learner cannot call trainer internals, inspect hidden generator state, or access locked labels.

## 7. Separate concept invention from active exploration

Session 10 required two stages. Preserve this separation:

**Stage A — Fixed-evidence concept test**
- Every learner receives the same source transition dataset.
- No learner chooses which source examples to collect.
- Compare D0–D3 and the specialist rule-learning baselines.
- This isolates representation and concept invention from exploration policy.

**Stage B — Interactive sample-efficiency test**
- Learners choose from the same legal action set.
- Compare active experiment selection with a passive/random action policy.
- Charge every action, reset, and query.
- Measure target-domain data needed after source learning.

A learner must not receive extra examples merely because its interface makes querying easier.

## 8. Accounting and CPU limits

Record at minimum:
- environment steps and resets;
- oracle queries;
- total examples and transitions;
- candidate rules generated and tested;
- search nodes or equivalent search effort;
- wall-clock training and prediction time;
- peak resident memory;
- serialized concept-library size;
- target-domain marginal cost and source-plus-target cumulative cost.

Start with deterministic, small graphs and a bounded candidate grammar. The first simulator should use Python's standard library if practical. Avoid GPU requirements and large external dependencies. If a specialist baseline requires external software, document it separately and do not make the core experiment depend on that installation.

## 9. Leakage and evaluation contract

The trainer internally separates development, validation, and locked-test seeds. The learner never receives those split labels. Locked tests are evaluated only after the language, learner settings, and mappings are frozen.

Required protections:
- randomized object identifiers and layouts;
- held-out graph sizes and topology families;
- nuisance features that are correlated only in some training examples;
- distinct outcome predicates across domains;
- paired seeds and matched action budgets;
- no hidden source-code access;
- no free resets or arbitrary-state oracle queries;
- explicit counterexamples for Domain C authorization near-misses.

For each target prediction, preserve the exact concept and mapping trace. An accuracy gain without evidence of actual concept use does not support the transfer claim.

## 10. Readiness gate before coding MECH-1

The following decisions are sufficiently specified for a first prototype:
- finite typed facts and opaque object IDs;
- positive, range-restricted relational clauses;
- optional predicate invention and recursion as separate conditions;
- finite least-fixed-point rule execution;
- explicit, evidence-backed predicate mappings;
- trainer/learner separation;
- fixed-evidence and interactive stages;
- matched resource and interaction accounting.

Still unresolved and requiring a short design review:
1. the exact generator implementations and their balance/coverage properties;
2. candidate-space size and practical search-budget calibration;
3. whether each specialist baseline can be reproduced fairly with the selected environment interface;
4. calibration results needed to set confirmatory thresholds and seed count.

Document 24 now specifies the v1 domains, candidate-search bounds, and a transparent mapping-proposal procedure.

**Decision:** MECH-1 now has a formal candidate language and API contract. It is ready for a focused implementation-design review, not yet for the confirmatory experiment. A small executable parser/evaluator and environment skeleton may be built as a technical spike, but no result should be treated as evidence until the generator, learner, and evaluation protocol are frozen and tested.

## 11. Prior-art references

- IRALe: incremental relational action-model learning and active exploration [R111]; see also the original conference publication [R1].
- Popper: learning programs by generating, testing, and constraining candidates; supports recursion [R117].
- POPPI: predicate invention using learning from failures [R118].
- ILP review: methods, language bias, recursion, and predicate invention [R05].

## 12. Next research

Session 12 completed the first detailed environment-generator and candidate-search specification in document 24. Session 13 should review the design's assumptions and candidate-space fairness. If no blocking issue appears, the first build target is a tiny standard-library-only schema validator, environment smoke test, and finite rule evaluator. It should not yet be the full learner or the confirmatory three-domain MECH-1 benchmark.
