# 10 — Learning Without Weight Updates

**Status:** Research synthesis and bounded MECH-0 experiment record. MECH-0 is a falsification instrument, not approval of the full Structural Learning AI. This document does not claim that the proposed mechanism is novel or that it has demonstrated intelligence.

## 1. Research question

Can an agent improve by changing explicit structures, rules, procedures, and memory in response to experience, rather than by adjusting learned connection weights in a neural network?

The key distinction is not "training versus no training." Any system that improves from experience has a learning process. The distinction is **what changes, how it changes, and what performs the computation afterward**.

A non-neural system can still use mathematics, statistics, search, and numbers. Counts, resource budgets, and uncertainty estimates are not automatically neural weights. The prohibited core mechanism is computation through artificial-neuron layers and learned connection weights, especially gradient-based adjustment and backpropagation.

## 2. What existing research already demonstrates

### 2.1 Program and abstraction learning

Stitch uses recurring structures in a corpus of programs to discover reusable library abstractions. Its authors report that, on their tested comparison, it was substantially faster and more memory-efficient than the compared deductive library-learning approach while retaining comparable or better library quality. This is a strong reference for a Structural Learning AI because the learned knowledge consists of reusable executable abstractions, not a set of neuron weights.

DreamCoder is also relevant because it grows a symbolic language of reusable program abstractions. However, the complete system uses a neural search policy. Rebirth can study its symbolic abstraction-learning ideas, but the full system does not meet the project's strict non-neural requirement.

Graph grammar induction provides another relevant technique: it can infer concise graph rewrite productions from positive and negative example graphs. This is evidence that a system can learn rules for transforming structures.

### 2.2 Learning machines through questions and counterexamples

Active automata learning infers state machines from observations and queries. A learner proposes a machine, asks questions about its behavior, and uses counterexamples to revise the model. A 2026 research agenda surveys the field and its open challenges.

This suggests a different learning loop from ordinary supervised parameter fitting: propose an explicit model, test it, locate a counterexample, and revise the model.

### 2.3 Local interaction and artificial chemistry

Artificial chemistry represents a computational world using possible components or "species," interaction or reaction rules, and an algorithm that controls the reaction environment. Chemical reaction networks are also being studied as information-processing systems.

This gives the Self-Organizing AI a plausible substrate: local components interact, and useful organization may emerge. It does not prove that an artificial chemistry becomes intelligent. A system can become complicated without learning to solve tasks.

Digital evolution is relevant to the Architecture Discovery and Self-Organizing tracks. Yet ordinary evolutionary optimization often selects candidates using an explicit fitness function and may lack meaningful interaction among individuals. If Rebirth uses evolution, it should test whether the ecosystem itself contributes to learning, not simply call mutation and selection "intelligence."

### 2.4 Neighboring approaches and important cautions

Hyperdimensional computing and vector-symbolic architectures offer non-standard symbolic computation using high-dimensional vectors. They are worth benchmarking as a neighboring paradigm, but they are not the same as a fully structural, event-driven system.

Graph rewriting and term rewriting are powerful ways to describe computation over structured objects. However, a rewriting formalism can also express or embed neural models. Therefore, using graphs or rewrite rules is not enough to establish that a system is fundamentally non-neural. Its actual state, operations, and learning mechanism must be inspected.

## 3. Proposed Rebirth hypothesis: Experience-to-Mechanism Learning

The proposed first experiment is a **Mechanism Learner** for the Structural Learning AI.

Its central idea is to make learned knowledge consist of explicit mechanisms that explain how situations change.

### Representation

The system stores four kinds of objects:

1. **Episodes:** a structured record of a situation, an action or intervention, the observed outcome, and relevant context.
2. **Mechanisms:** explicit rules describing preconditions and predicted effects.
3. **Experiments:** planned tests intended to distinguish competing mechanisms.
4. **Procedures:** reusable sequences or compositions of verified mechanisms.

A mechanism might have the form:

- When a particular relationship exists between objects A and B,
- and action X is applied to A,
- expect property Y of B to change,
- unless a listed context condition applies.

This is a typed symbolic rule, not a learned neuron or connection weight.

### Learning cycle

1. **Observe:** record episodes from interaction with an environment.
2. **Compare:** identify similarities and differences between episodes.
3. **Propose:** create candidate mechanisms that could explain repeated transitions.
4. **Experiment:** choose an action or intervention that would distinguish competing explanations.
5. **Check:** compare the predicted outcome with the actual outcome.
6. **Revise:** use counterexamples to reject, repair, or split a mechanism into context-specific cases.
7. **Compose:** combine reliable mechanisms into larger reusable procedures.
8. **Retain:** store the mechanism, its supporting episodes, its known exceptions, and its revision history.

A critical design choice is to avoid simply averaging contradictory evidence into a hidden numerical parameter. When a rule fails in a particular context, the system should consider whether its conditions are incomplete and whether it needs separate context-specific rules. The original rule and the counterexample should remain inspectable.

This is a hypothesis, not a claim that context splitting is unprecedented. Graph-grammar induction, inductive program synthesis, automata learning, and causal discovery already cover important pieces of this space.

## 4. The custom trainer: a world, not a weight optimizer

The trainer should be a separate program designed for this architecture. Its job is to create controlled environments, record interactions, provide objective outcomes, manage experiment budgets, and evaluate generalization. It should not directly insert the correct mechanism into the agent.

The trainer should generate tasks with hidden rules. At first, the environment should be deterministic and symbolic so that failures are easy to diagnose.

### Proposed environment levels

- **Level A — transformations:** learn how actions transform symbolic objects or sequences.
- **Level B — state machines:** infer hidden transition rules from sequences of observations and interventions.
- **Level C — causal relationships:** determine which variables affect which outcomes by designing controlled experiments.
- **Level D — context dependence:** discover when the same action has different effects under different conditions.
- **Level E — composition:** combine learned mechanisms to solve tasks that were not directly presented.
- **Level F — changing world:** detect when a previously valid mechanism stops applying after the environment changes.

The trainer should withhold some combinations and entire mechanisms until evaluation time. Otherwise, the agent may memorize the training examples instead of learning reusable mechanisms.

## 5. How to tell whether it is actually learning

Measure more than task accuracy.

| Measurement | What it tests |
|---|---|
| Held-out success | Can it solve unseen cases? |
| Compositional generalization | Can it combine known mechanisms in new ways? |
| Experiment efficiency | How many tests does it need to distinguish hypotheses? |
| Counterexample recovery | Can it correct a false mechanism without destroying useful knowledge? |
| Transfer | Do learned mechanisms help on new tasks? |
| Retention | Does useful knowledge survive later learning? |
| Explanation trace | Can it show the mechanisms and episodes behind a decision? |
| Resource cost | How much time and memory does learning require? |
| Robustness | Does it handle distractors, irrelevant details, and changed contexts? |

Important baselines:

- lookup table that memorizes observed cases;
- fixed hand-written rule system;
- search-only system that does not retain learned mechanisms;
- rule learner without active experiments;
- rule learner without counterexample-driven context splitting;
- rule learner with no mechanism composition.

These comparisons help reveal which component actually provides an advantage.

## 6. First build: MECH-0

The first implementation should be deliberately small.

**Environment:** a symbolic switch laboratory with a handful of objects and discrete state properties. Actions change the world according to hidden rules. Some rules depend on context, and the agent can choose experiments to identify them.

**Agent:** stores episodes, proposes explicit rules, predicts effects, chooses tests, and revises rules when contradicted.

**Trainer:** generates many reproducible worlds, tracks interaction budgets, evaluates on unseen combinations, and exports experiment logs.

**Implementation:** start with Python's standard library. No Streamlit, no heavyweight ML frameworks, no neural layers, no backpropagation, and no hidden learned weight tables.

### Build order

1. Implement the hidden-rule environment and deterministic evaluator.
2. Implement a simple lookup-table baseline.
3. Add episodic memory and an inspectable rule format.
4. Add candidate-mechanism generation.
5. Add active experiment selection.
6. Add counterexample-based rule revision.
7. Add mechanism composition.
8. Run repeated seeded evaluations and compare every ablation.

The smallest success criterion is not "it looks intelligent." It is: **after seeing a limited number of examples and choosing its own experiments, it discovers a reusable rule and correctly applies it to held-out combinations it has never seen.**

## 7. What this means for the three Rebirth AIs

| AI | Distinct computational substrate | Native learning process |
|---|---|---|
| Structural Learning | Explicit executable rules and procedures over symbolic structures | Infer, test, revise, and compose mechanisms |
| Self-Organizing | Components with local state, ports, and interaction rules | Reorganization through local interaction and environmental consequences |
| Architecture Discovery | Executable blueprints describing complete computational systems | Generate, sandbox, compare, and preserve useful designs |

The three should not share one hidden learner. They can share the task environments, experiment logging, and evaluation harness.

## 8. Research conclusion

There is no evidence from this literature review that a non-neural architecture will automatically match modern neural systems at broad language or perception tasks. The strongest evidence instead supports narrower claims: programs and rules can be induced, state machines can be learned from interaction, and local systems can produce complex organization.

The most promising first Rebirth experiment is therefore the Mechanism Learner. It is small enough to implement, has a clear non-neural computational basis, and can be tested with falsifiable experiments.

**Novelty status:** the ingredients have substantial prior art, including relational action-model learning and active model revision. MECH-0 is a bounded experimental prototype to measure the value of active query selection within a fixed candidate grammar. Its exploratory and confirmatory results are recorded in [19-mech0-experimental-spec.md](19-mech0-experimental-spec.md) and [20-mech0-pilot-results.md](20-mech0-pilot-results.md). This is research, not approval to implement the full Structural Learning AI. No new intelligence paradigm or novel architecture is claimed.
