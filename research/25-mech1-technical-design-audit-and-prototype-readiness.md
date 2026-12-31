# 25 — MECH-1 Technical Design Audit and Prototype Readiness

**Research session:** 13  
**Date:** 2026-12-30  
**Status:** Technical design audit. This document corrects and supersedes conflicting implementation details in documents 23–24. Not a confirmatory preregistration and not approval for the full Structural Learning AI.  
**Decision:** MECH-1 is ready for a narrow Python technical spike after the corrections below. It is not ready for a full predicate-invention learner or confirmatory benchmark.

## 1. Executive result

Session 13 independently reviewed the proposed task, candidate language, evaluator semantics, mapping procedure, and baseline fairness. Four material problems were found and corrected:

1. **Insufficient supervision per graph:** one source/target pair per episode could leave many different candidate mechanisms observationally equivalent. The generator must provide several endpoint examples per graph and across graph layouts.
2. **Ambiguous negative-example semantics:** absence of a derived fact is not automatically an observed negative label. The learner must receive explicit positive and negative target examples from complete snapshots.
3. **Inconsistent grammar limits:** the access-domain output rule requires an additional authorization condition, and the direct-rule control needs longer clauses than the recursive abstraction. Separate helper-rule and outcome-rule limits.
4. **Unbounded candidate enumeration risk:** a naive type-directed enumerator can grow combinatorially. Use staged, cost-ordered search with alpha-canonicalization, connected-clause construction, early example testing, and a hard measured budget.

Two additional clarifications are required:
- the graph/connector schemas are deliberately aligned in this first controlled transfer test; opaque predicate names prevent lexical matching, but the type/arity structure remains an explicit inductive bias;
- the first implementation is a technical evaluator and environment harness, not a claim that predicate invention or the full architecture has been solved.

**No confirmatory performance claim is made in this session.**

## 2. Prior-art verification and implications

### 2.1 POPPI

The POPPI paper explicitly formulates predicate invention as an answer-set-programming problem. It can select invented predicate arities and infer argument types from their use in the candidate program, rather than requiring a manually declared metarule for every invented concept. It also extends a generate/test/constrain learning loop with redundancy constraints [R118].

The paper reports that predicate invention can help when useful, but also makes clear that increasing the search space can cost time. Its experiments used explicit bounds on variables, body literals, and clauses; one experiment required a 3.8 GHz eight-core computer with 32 GB RAM, although the systems used a single CPU core [R118].

**MECH-1 consequence:** our first implementation's arity range and clause limits are a declared finite search bias. The learner chooses the actual arity and argument types within those bounds. This is **bounded predicate invention**, not unrestricted or fully open-ended invention, and must be described that way. Do not claim to reproduce POPPI with a simpler enumerator.

### 2.2 Popper

Popper's generate/test/constrain loop generates a candidate program, tests it against positive and negative examples, and adds constraints from failures to reduce future search. It supports recursive program learning, but it is not itself the same system as POPPI's automatic predicate invention [R117].

**MECH-1 consequence:** use a simple cost-ordered enumerator first. A later failure-learning pruner may be inspired by Popper, but must be separately described and evaluated. Do not call our implementation Popper or Poppi.

### 2.3 IRALe

IRALe learns relational action models online from complete state/action/state transitions, revising its model after prediction errors. Its agent actively selects actions to reach informative states [R111].

**MECH-1 consequence:** IRALe is a close action-model baseline, but MECH-1's explicit reusable-helper-predicate and cross-domain-mapping claims go beyond simply learning transition rules. Comparisons must state this scope difference.

### 2.4 Datalog

Core Datalog uses finite relations and rules; bottom-up evaluation repeatedly derives new facts until a fixed point is reached. Recursive reachability is a standard example [R121]. This gives our evaluator a clear finite execution semantics.

**MECH-1 consequence:** the runtime can safely use finite, function-free positive rules over the finite set of objects in an episode. The least-fixed-point derivation itself does not supply a complete-data assumption for every possible observation. We must specify how observed labels and negative examples are represented separately.

### 2.5 Graph benchmark leakage

Katsman, Lou, and Gilbert's 2026 study reports that some common graph benchmarks allow feature-only models to recover graph information, while other synthetic tasks do genuinely require graph structure [R122]. This is a graph-neural-network benchmark paper, not direct evidence about symbolic concept learning.

**MECH-1 consequence:** borrow the general lesson only: include relation-destroying controls, feature-only checks, randomized identifiers, and counterfactual pairs. Do not cite this as evidence that our symbolic experiment has already solved leakage.

## 3. Corrected learning problem

### 3.1 Multiple endpoint examples

Each episode must contain:
- one source object (battery, reservoir, or person);
- several target objects (lamps, tanks, or doors);
- one shared underlying network;
- multiple target probes or attempts, yielding separate positive or negative examples;
- action-generated changes to connector state across episodes.

The learner therefore sees multiple examples over the same local graph, plus new graph layouts and identifiers across episodes. The generator must ensure positive and negative endpoint outcomes, and path lengths of one, two, and three among source-training examples.

This is stronger than one label per graph, but it does not make the latent route predicate uniquely identifiable. Many logically different programs can fit a finite dataset. We handle this by retaining competing hypotheses, evaluating on held-out layouts and longer paths, inspecting proof traces, and removing the invented concept in a causal ablation.

### 3.2 Explicit target labels

Each observed target example contains:
- a complete permitted pre-action snapshot;
- the domain-specific query/action and its arguments;
- the domain-specific outcome predicate;
- an explicit Boolean outcome (positive or negative);
- the resulting observed transition, including any effect added or not added.

The learner must receive negative examples explicitly. It must not infer that every absent atom in an incomplete observation is false.

For this finite benchmark only, define a **closed-world evaluation contract for the specific target query**: every requested source/target probe in a complete snapshot receives an explicit true/false outcome. The evaluator predicts true when the candidate derives the target effect and false otherwise. Do not silently apply this assumption to arbitrary omitted facts or incomplete observations.

### 3.3 Common interaction shape, distinct domain predicates

All domains use the same outer record format, but keep domain-specific action and outcome predicate names. This is an API/container convenience, not a shared semantic outcome predicate.

Examples:
- Electrical action: `probe_lamp(battery, lamp)`; outcome: `illuminated(lamp)`.
- Fluid action: `probe_tank(reservoir, tank)`; outcome: `receiving_water(tank)`.
- Access action: `attempt_open(person, door)`; effect: `door_open(door)`.

The first two probes report whether the source currently affects the target. The access action attempts a state-changing effect. All are recorded as observed action/outcome examples; the task-specific outcome names remain distinct. This is a controlled relational mechanism-transfer experiment, not a claim that the three actions are identical.

## 4. Corrected domain representation

### 4.1 Why the schema changes

The earlier design represented always-available and gated connections using two distinct connector relations per domain. That forces candidate clauses to branch over connector categories and can make the direct/non-recursive baseline unnecessarily large.

Instead, represent each connection as an object with:
- one domain-local connection relation linking the connector object to its two endpoint objects;
- one domain-local state predicate indicating whether that connector currently permits transfer.

A fixed wire/pipe/corridor always has its state predicate present and has no toggle action. A switch/valve/gate has the state predicate only while closed/open/usable, according to its domain. The state fact is a primitive observation about a particular connector, not a precomputed path or route fact.

### 4.2 Electrical

Types: battery, terminal, lamp, connector.

Primitive schema (human-readable names for authors; the learner receives opaque names):
- `electrical_join(connector, terminal, terminal)`
- `conductive(connector)`
- `battery_at(battery, terminal)`
- `lamp_at(lamp, terminal)`

A wire connector is always conductive. A switch connector is conductive only while closed. The action `toggle_switch(connector)` is legal only for switch connectors and adds/removes the `conductive` fact.

The action `probe_lamp(battery, lamp)` returns the explicit outcome `illuminated(lamp)`.

### 4.3 Fluid

Types: reservoir, port, tank, conduit.

Primitive schema:
- `fluid_join(conduit, port, port)`
- `flow_enabled(conduit)`
- `reservoir_at(reservoir, port)`
- `tank_at(tank, port)`

A pipe is always flow-enabled. A valve conduit is flow-enabled only while open. `toggle_valve(conduit)` changes its state when legal.

The action `probe_tank(reservoir, tank)` returns the explicit outcome `receiving_water(tank)`.

### 4.4 Access

Types: person, room, door, passage.

Primitive schema:
- `passage_join(passage, room, room)`
- `gate_open(passage)`
- `person_at(person, room)`
- `door_at(door, room)`
- `authorized(person, door)`

A corridor passage is always open; a gated passage is open only while its gate is open. `toggle_gate(passage)` changes a gate state when legal.

The action `attempt_open(person, door)` adds `door_open(door)` only when both the route condition and the authorization condition hold. Failed attempts remain explicit negative effect examples.

### 4.5 Deliberately shared structure

The three domains share an isomorphic schema shape: connector-to-endpoints plus a connector-state predicate. All predicate and type names are independently permuted to opaque identifiers per domain and run. The learner does not receive source-to-target mappings.

This is a deliberate first-stage inductive bias. It tests whether a system can discover and map a structural mechanism despite different local vocabularies. It does **not** test arbitrary schema discovery. A later stress test should vary predicate arities or introduce additional connector representations to measure how brittle the mapping is.

## 5. Corrected candidate-program shapes and limits

### 5.1 Program components

A candidate consists of:
1. one or more clauses defining the domain's observed outcome predicate;
2. optionally, one invented helper predicate with a learner-chosen arity and argument types within the declared bounds;
3. one or more clauses defining that invented predicate.

The target outcome predicate is not invented. Its examples are the labelled positive/negative observations. The helper definition must be executable and must actually appear in the target prediction's derivation.

### 5.2 Illustrative hidden solution shape

For authors and unit tests only, a compact route abstraction can have:
- a base clause: a connector joins two endpoints and its state permits transfer;
- a recursive clause: an enabled connector joins the first endpoint to an intermediate endpoint, and the helper relation holds from the intermediate endpoint to the destination;
- a target outcome clause using source location, target location, and the helper relation.

The access outcome clause additionally requires authorization.

These shapes are **not** passed to the learner as templates, metarules, candidate seeds, or warm starts. They are author-side ground truth for validating the environment and evaluator. In particular, do not ship an explicit chain/route metarule to the learner and then describe recursion as independently discovered.

### 5.3 Three matched learning conditions

| Condition | Helper predicate | Recursion | Interpretation |
|---|---:|---:|---|
| D0 | None | No | Direct relational outcome rules, with paths explicitly unrolled to the maximum source-training path length |
| D1 | One | No | Invented non-recursive helper; it may contain separate clauses for path lengths one, two, and three |
| D2 | One | Yes | Invented helper may use recursive clauses; test whether the compact mechanism generalizes to longer paths |

D0 is a strong finite-depth control, not a strawman. D1 is permitted to fit all source-training path lengths using the same examples. D2 receives no extra examples.

### 5.4 Clause and variable limits

Use separate budgets for helper definitions and outcome rules:

- one invented predicate maximum;
- invented predicate arity 1–3, with the learner selecting its actual arity and types;
- up to three helper-definition clauses in D1;
- up to two helper-definition clauses in D2 for the first route-recursion candidate family, without preselecting their contents;
- up to six body literals per helper clause in the first source-training grammar;
- up to ten body literals per direct outcome clause in D0, enough for a three-hop path plus source/target/action conditions;
- up to five body literals per invented-helper outcome clause, including Domain C's authorization guard;
- at most six variables per clause;
- positive, function-free, range-restricted clauses only;
- no negation, arithmetic, external calls, mutual recursion, or invented-predicate nesting in v1;
- every body literal must be connected to existing variables, with new variables introduced through a type-correct predicate literal.

These are bounded engineering conditions. They are not a complete search space for all relational programs. Record any task that is outside the declared language as an expressivity failure, not as a learner failure.

### 5.5 Fairness condition

Source-training graphs must include positive routes of lengths 1, 2, and 3. The direct D0 and non-recursive D1 conditions must be able to represent all training examples up to length 3. Locked tests include routes longer than 3, with a separate larger-topology split.

If D0 or D1 cannot fit the source training set within the allowed search budget, do not proceed to a transfer comparison and call it a capability failure. First determine whether the cause is:
- candidate-space truncation;
- an expressivity limit;
- a bug in the learner;
- insufficient observations;
- or an incorrect task generator.

## 6. Candidate search: make the technical spike small and inspectable

A naive enumerator that forms every possible combination of predicates, variables, and argument positions will grow combinatorially. Do not materialize the full candidate space in memory.

The proposed bounded search loop is:

1. Enumerate one candidate program at a time in nondecreasing total-literal cost.
2. Alpha-canonicalize variables so renamings of the same program are deduplicated.
3. Generate clauses incrementally. Each newly introduced body atom must share an already-bound variable; new variables may be introduced only through a typed atom connected to the existing clause.
4. Reject type-inconsistent, disconnected, unsafe, duplicate, and prohibited-recursion candidates before evaluation.
5. Evaluate a candidate against a small development minibatch before the full training set; retain only candidates that cover at least one positive example and do not exceed a recorded negative-error bound.
6. Evaluate retained candidates on the complete training set. Preserve all consistent candidates up to a declared archive limit, not only the first one found.
7. Add a failure-derived pruning rule only after its soundness is separately established. Initially, pruning must be simple, deterministic, and logged.
8. Stop on either a candidate-count budget or a wall-clock budget. Report both, plus peak memory.

Do not claim that the first enumerator implements Popper or POPPI. It is a Rebirth-specific bounded search baseline. The POPPI prior art is stronger and should be reproduced or fairly adapted before claims about superiority to predicate-invention methods [R118].

The candidate generator must expose an estimate of the number of admissible signatures and a count of generated/visited candidates during calibration. A fixed candidate cap should be chosen from measured CPU and RAM behavior, not guessed in advance.

## 7. Evaluator semantics and proof provenance

### 7.1 Finite positive Datalog

- The active domain is the finite set of object identifiers in one episode.
- Rules contain no function symbols, so derivation is over a finite set of possible ground atoms.
- Evaluation repeatedly applies positive rules until no new atoms can be added.
- Every derived fact is stored once.
- Recursive rules cannot create an infinite chain of new object identifiers.

This is the standard finite fixed-point style of Datalog evaluation [R121].

### 7.2 Explicit negatives and closed-world boundary

The training set stores separate positive and negative target examples. Negative examples are not merely missing facts. For a complete snapshot and a specific requested target effect, the evaluator treats no derivation as a negative prediction. This benchmark-local closed-world convention must be documented at every interface boundary.

Primitive observations are complete for the generated episode. In a future partially observed environment, lack of a fact must not be interpreted as proof of its negation.

### 7.3 Proof traces

For each derived target fact, save a finite proof DAG:
- rule ID;
- variable substitution;
- supporting primitive facts;
- supporting previously derived facts;
- derivation round.

When a recursive rule re-derives an already known fact, do not add a cyclic proof edge. Retain the first finite derivation or another finite acyclic proof. An ablation that removes the invented predicate must remove all clauses defining and using it, then rerun evaluation.

## 8. Mapping audit

The first transfer condition is a controlled **schema-alignment** task. It is not unrestricted analogy.

The mapping routine should enumerate candidate correspondences between:
- source and target endpoint types;
- connector-object types;
- connection predicates and their endpoint argument positions;
- connector-state predicates;
- source-anchor and target-anchor predicates.

It should rank mappings using target-domain labelled examples and counterexamples. The correct mapping must not be exposed in the main condition. The oracle-mapping condition supplies the correct correspondences only as a diagnostic upper bound.

Mapping cost includes:
- candidate correspondences generated and tested;
- target examples consumed;
- wall-clock and memory;
- revisions and rejected mappings.

A mapping selected from one tiny graph may overfit. Confirm it on new target layouts and object IDs before accepting it.

## 9. Required technical-spike components

The first executable should contain only:

1. **Schema validator:** checks object types, predicate signatures, argument types, opaque IDs, and action schemas.
2. **Environment generator:** independently produces one electrical episode, one fluid episode, and one access episode, with deterministic seeds.
3. **Hidden-rule oracle:** creates outcome labels and transitions inside the trainer module only.
4. **Serialization boundary:** exports permitted observations, actions, explicit positive/negative labels, and transitions. The learner-facing package must not import the oracle.
5. **Positive Datalog evaluator:** handles finite facts, type checking, recursion, fixed-point termination, and proof provenance.
6. **Unit tests:** hand-calculated cases for direct routes, two/three-hop routes, longer routes, disconnected endpoints, alternative routes, closed connectors, and the authorization near-miss.

Do **not** build the complete candidate search, the benchmark leaderboard, a dashboard, neural baseline, or full Structural Learning AI in this first spike. First prove that the environments and evaluator behave exactly as specified.

### Suggested standard-library-only package

```text
experiments/mech1/
  README.md
  schema.py
  environments.py
  records.py
  oracle.py
  evaluator.py
  provenance.py
  tests/
    test_schema.py
    test_electrical.py
    test_fluid.py
    test_access.py
    test_datalog.py
    test_no_leakage.py
```

The hidden oracle should be isolated in a trainer-only module and omitted from learner-facing observations. This is an experiment harness, not security against a person with full local repository access; the important control is that the learner code's runtime interface cannot call or inspect the oracle.

## 10. Acceptance tests before proceeding

A technical spike is accepted only if all of these pass:

- identical seed plus identical configuration produces identical episode records;
- new seeds change graph structure and object IDs;
- each domain has multiple positive and negative endpoint examples;
- source training includes path lengths 1, 2, and 3;
- locked tests contain path lengths greater than 3;
- paired counterfactual examples differ in exactly the gate state or authorization fact under study;
- no primitive fact or observation contains a precomputed path, route, connected, reachable, powered, or flow result;
- every negative training example is explicitly represented;
- the target outcome is computed by the trainer oracle but not exported as a hidden label;
- Datalog evaluation terminates and returns the hand-checked closure for test programs;
- proof traces are finite, inspectable, and contain the helper predicate when it contributes;
- unauthorized but reachable access attempts remain negative;
- a relation-destroying control lowers performance to the expected chance/floor on the eventual benchmark.

If any acceptance test fails, stop and repair the harness before implementing the learner.

## 11. Session 13 decision

**Approved next step:** build the standard-library technical spike in Section 9 and acceptance-test it under Section 10.

**Not approved yet:** the candidate invention algorithm, full MECH-1 experiments, final statistical thresholds, the confirmatory seed count, or the full Structural Learning AI.

**Key measurement rule:** a future successful result must show all three: an explicit invented concept, evidence-backed cross-domain mapping, and a causal benefit from using the concept on held-out target tasks. Accuracy alone is insufficient.

## 12. Next session

Session 14 should implement the small technical spike, run its unit tests, and inspect the learner/trainer serialization boundary. It should not attempt to solve MECH-1 in one jump. If the tests pass, the next step will be a calibrated candidate-search prototype on the electrical source domain only.
