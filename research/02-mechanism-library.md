# 02 — Mechanism Library

**Historical research resource:** these are early candidate mechanisms and vocabulary, not commitments to the current four AI designs. Treat each mechanism as prior-art material to compare, not a selected Rebirth architecture.

These are candidate mechanisms to investigate, not a finished architecture.

## A. Rule and procedure structures
**Representation:** explicit condition-action rules, logical clauses, or executable procedures.

**Operations:** match, select, execute, compose, specialize, generalize, revise, delete.

**Learning options:** add a rule that explains a successful example; revise it after a counterexample; generalize common structure across rules; search for a shorter or cheaper program with equivalent behavior.

**Risks:** rule explosion, brittle conditions, expensive matching, and narrow memorization.

**Test:** learn a family of transformations from examples, then test new combinations of those transformations.

## B. Program graphs and rewrite systems
**Representation:** a program or procedure is a graph of operations and data dependencies.

**Operations:** insert node, delete node, replace operation, reconnect edges, create subroutine, inline subroutine, test equivalence.

**Learning options:** propose graph rewrites, evaluate against examples, keep changes that improve multiple tasks, and retain provenance for each change.

**Risks:** enormous candidate spaces, destructive edits, and overfitting to a scoring function.

**Test:** evolve a small program for string or grid transformations, then test whether learned subroutines transfer to new tasks.

## C. Event and causal structures
**Representation:** event records with entities, state before and after, time, action, context, observed outcome, prediction, and provenance.

**Operations:** link events, propose causes, compare repeated situations, simulate interventions, search for counterexamples, maintain competing causal models.

**Learning options:** revise a causal graph after a controlled intervention or surprising prediction error.

**Risks:** confusing correlation with causation, hidden variables, incomplete observations, and growth in competing models.

**Test:** interact with a small simulated world where the agent can change one factor at a time and observe what changes.

## D. Artificial-chemistry-like interactions
**Representation:** components or "molecules" with types, properties, ports, and local interaction rules.

**Operations:** encounter, bind, transform, split, decay, replicate, compartmentalize.

**Learning options:** let successful interaction patterns persist, permit new combinations, and evaluate whether new structures perform useful tasks.

**Risks:** uncontrolled growth, meaningless reactions, unstable dynamics, and high simulation cost.

**Test:** begin with a tiny reaction environment and measure whether persistent useful reaction cycles emerge under a defined objective.

## E. Local-state / cellular computation
**Representation:** discrete local units with small states and neighborhood relations.

**Operations:** update local state, exchange signals, create or remove local structures, change local rules within constraints.

**Learning options:** evolve local rules or let units alter their rules based on local feedback.

**Risks:** global behavior is difficult to predict or debug; computation may be expensive; complexity may have no semantic meaning.

**Test:** compare fixed local rules with adaptive local rules on a small pattern or navigation environment.

## F. Stigmergic shared workspace
**Representation:** an environment containing traces left by previous actions, each with a type, location, strength, age, and source.

**Operations:** deposit trace, read trace, reinforce, weaken, merge, invalidate.

**Learning options:** successful traces persist or attract more processing; unhelpful traces decay or are marked as disproven.

**Risks:** noisy reinforcement loops, stale information, and coordination instability.

**Test:** multiple independent symbolic solvers contribute to a common task. Compare a shared trace environment with direct message passing and a central scheduler.

## G. Tension / agenda systems
**Representation:** unresolved questions, goals, contradictions, or missing information. Each item tracks importance, uncertainty, cost, dependencies, and a resolution test.

**Operations:** create tension, decompose, prioritize, suspend, merge, resolve, reopen.

**Learning options:** improve estimates of which investigations are useful, how expensive they will be, and which subproblems unlock progress.

**Risks:** priority loops, starvation of low-priority questions, and optimizing the priority score instead of solving the task.

**Test:** give the system a multi-step puzzle and measure whether its agenda strategy reduces total work.

## H. Vector-symbolic representations (optional)
**Representation:** high-dimensional vectors standing for symbols, relationships, or structured records.

**Operations:** binding, bundling, permutation, similarity search, cleanup.

**Learning options:** update associations or build composite structures from examples.

**Risks:** approximate retrieval errors; encoding and dimension choices matter; it may not satisfy the strictest non-neural constraint.

**Test:** compare memory capacity and retrieval accuracy against explicit symbolic records on the same tasks.

---

## Cross-cutting design questions

1. What is the smallest unit of state?
2. What operations can change that state?
3. What information is retained from an experience?
4. What makes a change beneficial?
5. Can the system undo a harmful change?
6. How does it prevent unbounded growth?
7. How does it know when it is uncertain?
8. Can it explain which records or operations led to an answer?
9. Can it transfer a learned structure to a different task?
10. What would falsify the claim that the mechanism helps?

## Suggested minimal data contracts

### Experience record
- experience ID
- environment ID
- time step
- state before
- action
- state after
- observed outcome
- prediction
- prediction error
- source or provenance

### Candidate structure
- structure ID
- structure type
- definition
- inputs and outputs
- preconditions
- resource cost
- evidence for and against
- version
- parent structures

### Hypothesis
- hypothesis ID
- claim
- supporting experiences
- contradicting experiences
- assumptions
- confidence or score
- next discriminating test

A score is an estimate used for comparison, not proof that a hypothesis is true.
