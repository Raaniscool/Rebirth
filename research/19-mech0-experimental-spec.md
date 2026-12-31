# 19 — MECH-0 Experimental Specification

**Date:** 2026-12-30  
**Status:** Bounded research experiment; preregistered 100-seed confirmation completed; not approval of the full Structural Learning AI.  
**Scope:** Test whether active experiment selection helps a symbolic learner identify a reusable relational mechanism within an explicit, limited hypothesis language.

## 1. Claim under test

A learner that chooses experiments to distinguish competing mechanism hypotheses can identify the hidden mechanism with fewer environment queries than the same learner using passive random examples.

A second, narrower question is whether a learned relational mechanism generalizes beyond the training layouts and target object type.

This experiment does **not** test whether a system can invent an arbitrary concept or an unrestricted new computational language. It tests model selection and generalization inside a declared grammar.

## 2. Environment

Each case is a graph containing:

- a battery at node `0`;
- ordinary wire links, represented as `wired(x, y)`;
- switch links, represented as `switch_link(s, x, y)`;
- each switch's observed state, represented as `closed(s)` or its negation;
- a target object with an observed type, such as `lamp` or `door`;
- a target colour, used as a deliberate nuisance variable.

The learner receives the graph facts and the observed target effect. For a lamp, the effect is described as `on(lamp)`; for a door, it is `unlocked(door)`. The experiment harness normalizes these to a positive or negative target-effect observation for the single latent relation being studied. There is no input predicate named `powered` supplied to the learner. The learner labels its own candidate latent predicate `P0`.

The hidden rule is: ordinary wires conduct; a switch link conducts only while closed; the target effect occurs exactly when a path exists from the battery to the target. The path may be longer than any training example.

The environment oracle is implemented independently from the candidate predictor so that the learner does not call the same prediction function to obtain ground truth.

## 3. Candidate language and inductive bias

The candidate generator creates 48 explicit hypotheses from the Cartesian product of:

- maximum path depth: `1`, `2`, `3`, or recursive/unbounded;
- switch policy: ignore switches, use closed switches, use open switches, or use all switches;
- colour policy: any colour, amber only, or blue only.

The candidate rule is interpreted as a latent unary predicate `P0(target)`. The true rule is present in the candidate set.

This is a strong and intentional inductive bias. Recursion is not discovered from nothing: the learner is allowed to select a recursive path hypothesis. A later experiment must compare different rule languages and include a learner that has no recursive operator.

The learner keeps the hypotheses consistent with every observed example. If multiple hypotheses remain, it selects the one with the shortest declared description length. Recursive paths carry a higher complexity cost than finite paths.

## 4. Initial evidence and query process

Every learner receives the same four initial examples. These examples deliberately make target colour correlate with the outcome: the positive examples use amber targets and the negative examples use blue targets. This makes colour a confounder that must be rejected through further experiments.

The development/query pool contains 220 cases built from short paths (up to five links) and small graphs. Every additional oracle query costs one unit. Query setup costs, travel costs, and multi-step action sequences are not modeled in this first version.

Three methods are compared:

1. **Lookup:** remembers exact cases and returns its default on unseen cases.
2. **Passive:** uses the same candidate grammar and update rule, but chooses an unqueried case randomly.
3. **Active:** uses the same candidate grammar and update rule, but selects an unqueried case on which the remaining candidates disagree most. Disagreement is measured by binary entropy.

Active and passive receive the same initial examples, oracle access, candidate set, update rule, and additional query budget. The active method is allowed to choose more informative cases because that is the capability being tested, not an extra information allowance.

## 5. Evaluation splits

The locked test set contains 96 cases, balanced between positive and negative outcomes. It uses:

- paths of six to eight links, beyond the initial examples and query paths;
- larger sparse graphs with 12–16 nodes and paths of six to ten links;
- near-misses with a missing wire;
- open-switch and closed-switch counterfactuals;
- both lamp and door targets;
- both amber and blue target colours.

Initial examples, query candidates, and locked test cases are checked for exact-key overlap. The query pool and locked test use separate generator calls and distinct size/path ranges.

The door-only portion is a type-transfer stress test: the learner receives lamp examples and is evaluated on doors. The current candidate language is target-type invariant, so this is **not** yet a test of whether the learner can decide when a concept should or should not transfer to a new type. A later version must allow type-specific hypotheses and test that distinction.

## 6. Measurements

Primary:

- locked-test accuracy at equal query budgets;
- fraction of runs selecting the exact hidden hypothesis;
- additional oracle queries required to identify the correct hypothesis;
- active-versus-passive difference across independent seeds.

Secondary:

- held-out door accuracy;
- remaining hypothesis count;
- memory and runtime;
- the actual query sequence selected by each strategy.

## 7. Confirmatory criteria (frozen before the confirmation run)

The first 50-seed run is exploratory because the thresholds below were not frozen before that run. For the independent 100-seed run at a budget of three additional queries, the criteria were:

- active selects the exact hidden hypothesis in at least 90 of 100 runs;
- active mean locked-test accuracy is at least 0.95;
- active mean locked-test accuracy exceeds passive by at least 0.20;
- all split-overlap assertions and automated tests pass.

The 100-seed run used seeds 1000–1099, with the same fixed code, generator, grammar, and three-query budget. It passed all criteria: active recovered the exact hidden hypothesis in 100/100 runs, achieved mean locked-test accuracy 1.000, and exceeded passive mean accuracy by 0.405 (passive mean 0.595). The query/test split checks and all eight automated tests passed. See [20-mech0-pilot-results.md](20-mech0-pilot-results.md) for full results.

Passing these criteria supports only the narrow claim about this hypothesis family and environment. It does not approve full implementation or establish open-ended mechanism invention.

## 8. Required next experiments

Before treating MECH-0 as evidence for the full Structural Learning AI:

1. Add type-guard candidates and test transfer versus inappropriate overgeneralization.
2. Add a rule-change phase and measure revision, not just initial identification.
3. Compare a finite-depth-only language against the recursive grammar arm.
4. Add trace reuse and relational ILP/predicate-invention baselines.
5. Add a relational action-model learning baseline, especially IRALe-style active relational rule revision. Do not assume it is identical to predicate invention; document the task mismatch.
6. Charge for action sequences, setup, resets, and experiment costs rather than assuming arbitrary free-state queries.
7. Create fresh, locked task generators and publish the exact configuration before confirmatory evaluation.

## 9. Interpretation boundary

A successful result would show that active disagreement-based query selection can help choose among 48 known rule hypotheses in this artificial world. It would not establish a new AI architecture, unrestricted concept invention, causal reasoning in general, language understanding, or general intelligence.

Full Structural Learning AI implementation remains unapproved. MECH-0 is a small research instrument to test and potentially falsify one mechanism claim.
