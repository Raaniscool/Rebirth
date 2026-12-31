# 24 — MECH-1 Environment Generators and Candidate Search

**Research session:** 12  
**Date:** 2026-12-30  
**Status:** Initial Session 12 design; superseded for v1 implementation details by Session 13 document 25. Retained as design history. Do not implement conflicting schema, candidate-limit, or readiness details from this file. Not preregistered; the confirmatory experiment is not approved.  
**Build target:** A deterministic, standard-library-only CPU simulator and a bounded symbolic candidate generator.

## 1. Session decision

MECH-1 will use three small relational environments with a deliberately shared hidden mechanism: **a source can affect a target when an eligible route connects them**. The third environment adds an independent authorization guard.

The domains look different at the surface:
- electrical transfer: wires and closed switches, battery and lamp;
- fluid transfer: pipes and open valves, reservoir and tank;
- physical access: corridors and open gates, person and door, plus authorization.

The shared route is not provided as a fact or primitive. The learner must infer an executable relation from local observations. Predicate names and object IDs supplied to the learner will be opaque identifiers, not semantic English labels.

**Scope limit:** these are three related network domains. Success would support a narrow claim about relational route-mechanism invention and selective transfer, not general concept formation or transfer between arbitrary unrelated domains. A non-network follow-up domain would be needed for broader claims.

## 2. Generator contract shared by all domains

### 2.1 Graph structure

Each episode contains:
- a finite set of location objects;
- fixed always-available connectors;
- stateful gated connectors;
- one source-side anchor and one target-side anchor;
- a set of connector-state facts;
- a domain-specific observable outcome.

The underlying undirected graph is generated from one of several topology families:
1. random spanning tree with independently added shortcut edges;
2. sparse random graph;
3. a held-out or separately measured structured family, such as a perturbed grid or two-cluster graph with connecting bridges.

For the first implementation, use small graphs:
- source training and target calibration: 6–10 location nodes;
- ordinary locked test: new graphs at 6–10 nodes;
- size-generalization locked test: 11–16 nodes.

These are proposed starting ranges, not final thresholds. Generator calibration must confirm that each family yields both positive and negative cases and enough varied path lengths.

A physical connection is represented by relations between objects, not by a precomputed adjacency, route, or reachability fact. Undirected connections are exposed as two directed ground facts so the learner does not need a special undirected operator.

### 2.2 Gated and fixed connectors

Every underlying connection is assigned one of two forms:
- a fixed connector, which is always eligible;
- a gated connector, which is eligible only when its local state predicate is true.

Gate states are independently randomized, subject to a balanced example-generation procedure. Some graphs have alternative routes, so closing one gate does not always disconnect the source from the target. Other graphs contain a critical gate whose state changes the outcome.

The generator should include:
- a route that remains available despite an unrelated closed gate;
- a route blocked by one closed gate;
- multiple alternative routes;
- a graph with no source-to-target route;
- a near-miss pair differing only in one relevant gate state.

The main generator must not expose the hidden active-edge set or a precomputed path.

### 2.3 Opaque names and type signatures

Within one experimental run, each domain receives a stable but randomly permuted set of predicate and type identifiers. Object identifiers are randomized independently per episode. The learner can see:
- predicate arity;
- declared argument types;
- observed facts;
- which local actions are legal;
- observed before/after transitions.

It does not receive human-readable predicate names such as `wire_link`, `valve_open`, or `authorized`, nor does it receive cross-domain symbol correspondences. Human-readable names in this document are for explaining the generator only.

This prevents a learner from relying on English word similarity. The stable schema IDs within a domain still allow it to accumulate knowledge across that domain's episodes.

## 3. Domain A — Electrical transfer (source domain)

### 3.1 Object types

- battery
- terminal
- lamp
- wire
- switch

### 3.2 Primitive facts

Human-readable schema used by the experiment author:

```text
wire_link(terminal_a, terminal_b)
switch_between(switch, terminal_a, terminal_b)
switch_closed(switch)
battery_at(battery, terminal)
lamp_at(lamp, terminal)
```

Each wire connects exactly two terminals. Each switch connects exactly two terminals. A wire is always eligible; a switch is eligible only while its `switch_closed` fact is present.

### 3.3 Hidden outcome rule

`lit(lamp)` is true exactly when there is at least one route from the battery's terminal to the lamp's terminal using:
- any `wire_link`; and
- any `switch_between` whose switch has `switch_closed`.

No primitive predicate named path, route, connected, conductive, or reachable is supplied.

### 3.4 Action

`toggle_switch(switch)` changes that switch from closed to open or from open to closed. The learner sees the before and after facts, including whether `lit(lamp)` changed. Each toggle costs one environment step.

## 4. Domain B — Fluid transfer (first target domain)

### 4.1 Object types

- reservoir
- port
- tank
- pipe
- valve

### 4.2 Primitive facts

```text
pipe_link(port_a, port_b)
valve_between(valve, port_a, port_b)
valve_open(valve)
reservoir_at(reservoir, port)
tank_at(tank, port)
```

Each pipe connects two ports and is always eligible. Each valve connects two ports and is eligible only while its `valve_open` fact is present.

### 4.3 Hidden outcome rule

`receiving_water(tank)` is true exactly when at least one eligible route connects the reservoir's port to the tank's port.

The outcome predicate is intentionally different from Domain A's `lit`. The evaluator must not translate both outcomes into a shared `active(target)` label.

### 4.4 Action

`toggle_valve(valve)` changes its open/closed state. The learner sees the before and after facts and whether `receiving_water(tank)` changed. Each toggle costs one environment step.

## 5. Domain C — Access with authorization (selective-transfer domain)

### 5.1 Object types

- person
- room
- corridor
- gate
- door

### 5.2 Primitive facts

```text
corridor_link(room_a, room_b)
gate_between(gate, room_a, room_b)
gate_open(gate)
person_at(person, room)
door_at(door, room)
authorized(person, door)
```

Corridors are always eligible. Gates connect two rooms and are eligible only while their `gate_open` fact is present. The person and door each have a fixed room location for one episode.

### 5.3 Hidden outcome rule

An initially closed door becomes open after `attempt_open(person, door)` exactly when both conditions hold:
1. an eligible route connects the person's room to the door's room; and
2. `authorized(person, door)` is present.

A route without authorization must fail. Authorization without a route must also fail. The route-like mechanism from A/B is therefore useful but insufficient by itself.

### 5.4 Action

`attempt_open(person, door)` is legal for the episode's person and door. It costs one environment step. On success, the transition adds `door_open(door)`; otherwise the door remains closed. The failed attempt is still returned as an observed transition and counts as evidence.

The generator must include all four combinations of route availability and authorization, especially paired cases with identical layouts and gate states but opposite authorization facts.

## 6. Hidden generator rule versus learner-visible observations

The trainer owns the generator code and hidden outcome functions. The learner receives only the observation/action/transition records specified in document 23.

In particular, the learner does not receive:
- an active-edge list;
- a path or reachability answer;
- the hidden rule implementation;
- a success label attached to a task before it performs or is shown the relevant action;
- locked-test examples or split identifiers;
- semantic predicate names or source-to-target mappings.

For the fixed-evidence stage, the trainer may deliver a frozen collection of complete observed transitions. For the interactive stage, it returns only the transition resulting from the learner's chosen legal action.

The trainer may compute labels internally for scoring, but must never serialize those hidden labels into the learner's input.

## 7. Candidate language and bounded search procedure

### 7.1 What the learner may invent

The main predicate-invention condition may introduce at most one auxiliary relation per learning task in the first MECH-1 prototype. Its arity and argument types are selected from a declared finite search space rather than supplied as a ready-made answer. The intended route abstraction is binary, but the learner's candidate search should initially consider arities 1–3 so this assumption is visible and auditable.

The language uses positive, function-free, range-restricted Horn clauses. No negation, arithmetic, external calls, or unrestricted function terms are allowed in v1.

### 7.2 Candidate bounds

Provisional development limits:
- at most one invented predicate per task;
- arity 1–3;
- at most three defining clauses for that predicate;
- at most three body literals per clause;
- at most two existential variables per clause;
- only type-correct literals;
- each new body literal must connect to an existing variable in the clause (no disconnected fact components);
- at most one recursive predicate symbol, which may refer to the invented predicate itself;
- no mutual recursion or invented-predicate nesting in v1;
- a fixed, recorded candidate/search-node budget per run.

These are engineering bounds for a small CPU experiment, not claims about the full hypothesis space. Candidate counts and rejected candidates must be logged. If the correct mechanism is excluded by these limits, the experiment must be marked inexpressive rather than silently expanding the language after looking at locked-test results.

### 7.3 Candidate generation

Use a transparent type-directed enumerator for the first technical implementation:

1. Enumerate possible invented-predicate signatures from available type signatures and arities.
2. Enumerate range-restricted clause skeletons with variables, predicate literals, and legal argument-position sharing.
3. Reject ill-typed or disconnected clauses before evaluation.
4. Canonicalize variable names so syntactically identical programs are not counted multiple times.
5. Execute candidates using finite positive Datalog semantics.
6. Compare derived predictions against observed positive and negative examples.
7. Retain consistent candidates or a ranked set of near-consistent candidates, preserving multiple hypotheses when evidence is ambiguous.
8. When a candidate fails, store the failing example and the exact proof or missing-proof trace. Failure constraints may prune future candidates, but the first technical spike must distinguish simple enumeration from any Popper-inspired generate-test-constrain extension.

The first prototype must not be called Popper or POPPI. It is a Rebirth bounded enumerator unless the published algorithm is actually reproduced. Popper and POPPI remain specialist external baselines [R117], [R118].

### 7.4 Recursion conditions

Compare three practical conditions rather than treating recursion as a free default:

- **Direct-rule control:** no invented predicate; only direct target rules within the same clause-length budget.
- **Invented, non-recursive:** one invented predicate is allowed, but its definition cannot refer to itself.
- **Invented, recursive:** one invented predicate is allowed to have a recursive definition under finite least-fixed-point semantics.

The non-recursive condition is expected to struggle with routes longer than the bounded clause depth. That is a meaningful result, not a reason to add recursion after seeing locked-test outcomes.

The candidate search must not seed a route rule, a transitive-closure template, or a correct mapping. It may enumerate recursive clause forms under the declared grammar.

### 7.5 Fairness for direct-rule and non-recursive controls

A direct-rule learner must not be made artificially incapable by a clause limit that is shorter than the paths it sees during source training. For each source-training configuration, record the longest simple source-to-target path that occurs in the training examples. The no-invention baseline may express paths up to that observed training maximum using direct, non-recursive clauses. The non-recursive invention condition receives the same maximum unrolled path depth.

The recursive condition receives no extra observations or search budget. Its possible advantage is a shorter reusable definition that composes to longer paths, not a larger training set or a larger compute allowance.

All three conditions must share:
- the same primitive facts and transition examples;
- the same target labels and evidence schedule;
- the same maximum environment interactions;
- matched wall-clock, memory, and candidate-evaluation budgets;
- a logged count of generated, tested, rejected, and retained programs.

If the direct or non-recursive search cannot enumerate its full declared space within budget, report search truncation separately from representational failure. Do not call that a clean capability failure. Development calibration must verify that D0/D1 can fit the source training evidence on at least the declared training path-depth range before the comparison is frozen.

## 8. Cross-domain mapping proposal procedure

A source concept is stored independently from the source domain's local predicate identifiers. Its definition is accompanied by an inspectable role graph:
- invented predicate arguments and types;
- source primitive predicates used;
- argument positions and variable-sharing relationships;
- state predicates linked to gated connectors;
- recursive dependencies, if any.

For a target domain, the mapping module should:

1. Enumerate target predicates with compatible arity.
2. Enumerate argument-position permutations and type correspondences that preserve the source concept's variable-sharing pattern.
3. Identify candidate local state predicates that refer to the same object role as a gated connector relation.
4. Produce a ranked set of candidate mappings, not a single forced answer.
5. Evaluate mapped concepts on target-domain observations and counterexamples.
6. Retain, revise, or reject mappings, recording evidence and search effort.

The main condition learns mappings from target observations. The oracle-mapping condition supplies the correct correspondence only as a diagnostic upper bound.

**Important scope note:** this is schema- and transition-guided mapping between deliberately related domains. It is not arbitrary language translation or open-world analogy. The first benchmark should establish whether the controlled case works before making it harder.

## 9. Dataset construction and anti-shortcut controls

### 9.1 Split design

Separate data by topology seed and family, not by randomly splitting individual transitions from the same graph. No underlying graph may appear in more than one split.

- Development: used to debug generators and candidate search.
- Calibration: used to estimate difficulty and choose resource limits.
- Validation: used to select configurations before freezing.
- Locked test: unseen topology seeds and at least one separately evaluated topology family.

Test both new graphs at familiar sizes and larger graphs at 11–16 nodes. Report these separately.

### 9.2 Confound controls

- Randomize object IDs every episode.
- Randomly permute opaque predicate/type identifiers per run.
- Balance positive and negative outcomes within graph-size and topology strata.
- Keep node degree, edge order, object ID, and arbitrary object attributes uninformative.
- Use nuisance attributes that are independent in the primary test.
- Include a separate nuisance-trap split where an irrelevant marker is correlated with the answer during a subset of source training and then neutralized or reversed at target/test time.
- Include counterfactual pairs where one gate state or one authorization fact changes and all other facts remain identical.
- Include multiple routes, irrelevant closed gates, isolated nodes, cycles, and disconnected source-target cases.
- Ensure no precomputed path or target-distance feature is included.

A 2026 graph-benchmark study showed that apparently strong graph-task results can be driven by features that leak graph structure, motivating explicit feature-only and structural controls. MECH-1 is symbolic rather than a GNN benchmark, but the same general lesson applies: verify that the input does not accidentally encode the answer [R122].

### 9.3 Domain sequence

1. Learn a candidate abstraction from electrical transitions in Domain A.
2. Transfer the abstraction to Domain B with learned predicate/type mappings; compare with a fresh learner and an oracle-mapping diagnostic.
3. Transfer to Domain C; measure whether the learner uses the route abstraction but adds the authorization guard.
4. Run all three stages on unseen graph layouts and the separately held-out topology family.

## 10. Metrics and required logs

Primary measures:
- held-out prediction accuracy per domain;
- positive and negative precision/recall, not accuracy alone;
- target-domain interactions required to reach a preregistered threshold;
- cumulative source-plus-target interaction cost;
- false-positive door-opening predictions on unauthorized cases;
- proportion of target predictions with a proof trace that actually uses the transferred concept;
- mapping accuracy and mapping cost.

Resource measures:
- candidate programs generated/evaluated;
- search nodes and pruning counts;
- wall-clock time;
- peak resident memory;
- environment steps, resets, and query count;
- serialized concept-library size.

Retain the exact learned program, mappings, transition log, proof traces, counterexamples, and generator configuration for each seed.

## 11. Baselines and fair comparison

Minimum:
- fresh target learner with no source knowledge;
- episode replay without an explicit concept library;
- direct-rule learner;
- the Rebirth invented/non-recursive and invented/recursive conditions;
- Popper as a recursive ILP baseline where its task interface can be matched;
- POPPI as a predicate-invention baseline where its input and search assumptions can be matched;
- an IRALe-style incremental action-model baseline;
- a TRAMP-style transfer baseline or explicitly documented feasibility gap;
- oracle mapping and oracle abstraction as diagnostic upper bounds only.

A hand-built approximation inspired by a published method must be labeled as an approximation, never as the published method itself. All source training, mapping construction, target observations, compute, and storage must be counted. TRAMP is directly relevant because it explicitly transfers source action models through structural mappings and target evidence [R116]. IRALe is relevant because it revises relational action rules when transitions contradict current predictions [R111].

## 11A. Author-side hidden-rule oracle (never sent to the learner)

The following equations define the intended task family for generator implementation and unit tests. They use readable names for clarity; learner-facing schemas use opaque identifiers as described in section 2.3. These equations are the evaluator's private oracle, not candidate rules, training labels, or features supplied to the learner.

Electrical oracle:

```text
route(X,Y) :- wire_link(X,Y).
route(X,Y) :- switch_between(S,X,Y), switch_closed(S).
route(X,Y) :- route(X,Z), route(Z,Y).
lit(L) :- battery_at(B,X), lamp_at(L,Y), route(X,Y).
```

Fluid oracle has the same route structure over `pipe_link`, `valve_between`, and `valve_open`, with the distinct target `receiving_water(T)` anchored by `reservoir_at` and `tank_at`.

Access oracle uses `corridor_link`, `gate_between`, and `gate_open` for the route, but its door-opening effect additionally requires `authorized(P,D)`, with endpoints anchored by `person_at` and `door_at`.

Unit tests may use these oracle functions to validate the environment generator. The learner process must not be able to import, inspect, or call them.

## 12. Readiness decision

**Now specified well enough for a technical spike:**
- all three domain schemas and their observable outcomes;
- allowed actions and transition effects;
- shared latent route mechanism and Domain C authorization guard;
- opaque symbols and object identities;
- topology families, size ranges, and split principles;
- candidate language bounds and three comparison conditions;
- a transparent mapping-proposal procedure;
- trainer/learner separation and accounting.

**Still required before a confirmatory MECH-1 run:**
1. implement and unit-test each generator independently;
2. verify positive/negative balance and all four Domain C route/authorization combinations;
3. implement the finite Datalog evaluator and test recursion on small hand-checked cases;
4. measure candidate-space size and choose a feasible search budget using development data only;
5. establish which specialist baselines can be run fairly;
6. perform calibration, freeze the protocol, and preregister numerical thresholds and seed count.

**Decision:** MECH-1 is ready for a narrow technical spike: environment generators, observation/action serialization, and the finite rule evaluator. It is not yet ready for the full learner or confirmatory benchmark. No result from a technical smoke test should be presented as evidence of concept invention.

## 13. Prior-art references

- ILP and predicate-invention challenges: [R05].
- POPPI predicate invention and the difficulty of choosing invented predicate arity/types: [R118].
- Popper generate-test-constrain and recursive program learning: [R117].
- Incremental relational action-model learning: [R111].
- Cross-domain action-model transfer and structural mappings: [R116].
- Datalog finite least-fixed-point and recursive query semantics: [R121].
- Graph benchmark leakage and structural controls: [R122].

## 14. Next research / build step

Session 13 should review the technical spike architecture, especially the evaluator's semantics and the mapping algorithm's inductive bias. If no blocking issue appears, the next work item is a tiny standard-library-only implementation of:
1. schema validation and opaque symbol tables;
2. the three independent environment generators;
3. observation/action/transition records;
4. a finite positive Datalog evaluator with proof provenance;
5. smoke tests for each hidden outcome function.

The first executable should be a test harness, not a dashboard and not the complete Structural Learning AI.
