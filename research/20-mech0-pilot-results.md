# 20 — MECH-0 Pilot Results and Interpretation

**Date:** 2026-12-30  
**Experiment:** `experiments/mech0/mech0.py`  
**Status:** Exploratory pilot and preregistered 100-seed confirmation complete; full Structural Learning AI remains unapproved.

## 1. Pilot configuration

The prototype uses Python's standard library only. It compares:

- exact-case lookup;
- passive random selection among unqueried cases;
- active selection by maximum disagreement among remaining hypotheses.

All methods receive the same four initial examples. The active and passive learners use the same 48-hypothesis grammar and update procedure, and are charged the same number of additional oracle queries. The hidden environment oracle is implemented independently from candidate prediction.

The locked test has 96 cases with equal positive and negative labels. Query paths are no longer than five links; the locked tests include longer six-to-eight-link paths and larger 12–16-node graphs. Lamp examples are used for learning; both lamps and doors appear in the locked test.

The initial pilot used 50 random seeds. Its thresholds were not preregistered, so these results are exploratory, not confirmatory.

## 2. Exploratory pilot results

The following values are mean locked-test accuracy across 50 seeds. “Exact rule” is the number of runs selecting the complete hidden hypothesis, out of 50.

| Extra queries | Active accuracy | Passive accuracy | Lookup accuracy | Active exact rule | Passive exact rule |
|---:|---:|---:|---:|---:|---:|
| 0 | 0.500 | 0.500 | 0.500 | 0/50 | 0/50 |
| 2 | 0.720 | 0.530 | 0.500 | 22/50 | 3/50 |
| 3 | 1.000 | 0.560 | 0.500 | 50/50 | 6/50 |
| 6 | 1.000 | 0.610 | 0.500 | 50/50 | 11/50 |
| 12 | 1.000 | 0.700 | 0.500 | 50/50 | 20/50 |

At three extra queries, active accuracy had standard deviation 0.000 across seeds and passive accuracy had standard deviation 0.164. At twelve queries, passive standard deviation was 0.247. The active learner reached the correct rule in all 50 runs by query three under this task configuration.

## 3. Preregistered confirmatory run

Before this run, document 19 fixed the following thresholds for 100 new seeds and a budget of three additional queries: exact-rule recovery in at least 90/100 active runs, active mean accuracy of at least 0.95, and an active-minus-passive accuracy advantage of at least 0.20. The run used seeds 1000–1099, with no code, grammar, generator, or thresholds changed after the exploratory pilot.

| Measure | Active | Passive |
|---|---:|---:|
| Mean locked-test accuracy | **1.000** | 0.595 |
| Standard deviation | 0.000 | 0.197 |
| Exact hidden-rule recovery | **100/100** | 19/100 |
| Mean held-out door accuracy | **1.000** | 0.593 |

The paired mean accuracy advantage was 0.405 (standard deviation 0.197; approximate paired 95% t interval 0.366–0.444). Active was better in 81/100 paired seeds, tied in 19/100, and worse in none. All three preregistered numerical thresholds were met. The query/test split checks passed and the automated test suite passed 8/8 tests.

The reproducibility files are `experiments/mech0/run_confirmatory.py`, `confirmatory_summary.json`, and `confirmatory_per_seed.csv`.

## 4. What this supports

The exploratory and confirmatory results support a narrow conclusion: when the correct model is present in this finite 48-candidate set, selecting queries where candidate predictions disagree can isolate the model much faster than random passive sampling from the same pool under this fixed environment and query distribution.

The deliberately confounded colour examples also show why the learner needs experiments that separate a genuine relational rule from an incidental feature correlation.

## 5. What it does not support

The result does not show that MECH-0 invented recursion or independently discovered the concept of power. Recursion is already an explicit candidate in the hypothesis grammar, and the true hypothesis is guaranteed to be in the 48-candidate set.

The transfer result is also limited. Door target types are held out, but the candidate language does not permit type-specific guards. It therefore tests transfer under a type-invariant language, not the ability to decide whether transfer is appropriate.

Neither run compares an implemented ILP learner, an active relational action-model learner, a finite-state learner, or a trace-abstraction learner. It does not model action-sequence costs, noisy observations, or a changing hidden rule. The task generator and hypothesis language were designed together by the same project, which creates a risk of favorable benchmark alignment.

## 6. Current decision

**Keep the active-experiment hypothesis alive, but do not approve the full Structural Learning AI.** The result is strong enough to justify a more rigorous replication and harder baselines. It is not strong enough for a novelty claim.

The preregistered thresholds passed, so retain active disagreement-based selection as a promising component for further tests. The next important test is harder: determine whether a learner can invent a reusable latent predicate and decide when it should and should not transfer, while the hypothesis language allows type-specific alternatives. Then compare directly against action-model learning, relational ILP/predicate invention, finite-state learning, and trace-library abstraction. The result still does not approve full Structural Learning AI implementation.
