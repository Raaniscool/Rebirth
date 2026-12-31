# 04 — Experimental Roadmap

**Goal:** determine whether alternative computational architectures learn useful behavior, generalize, and remain efficient.

Do not begin by training a general-purpose chatbot. That mixes language understanding, factual knowledge, world modeling, planning, and evaluation. Start with small environments where success and failure are observable.

## Phase 0 — Define a shared experimental environment

Build a tiny deterministic environment with a clearly defined state, small action set, observable outcomes, optional hidden rules, reproducible resets, and tasks that can be combined into held-out compositions.

Suggested task families:
1. **Sequence transformations:** learn small rules that change strings or symbol sequences.
2. **Grid-world navigation:** learn action sequences and environmental rules.
3. **Causal toy world:** discover what switches, barriers, objects, and actions cause.
4. **Object manipulation:** plan multi-step transformations using a small set of tools.
5. **Compositional puzzles:** combine known primitives in new orders.

Keep the environment and evaluator independent of the architecture implementation.

## Phase 1 — Build reference baselines

At minimum compare against:
- **Lookup baseline:** memorizes training examples; reveals how much can be solved without generalization.
- **Fixed-rule baseline:** a small hand-authored rule set; reveals the effect of starting knowledge.
- **Search baseline:** tries candidate procedures without persistent structural learning.
- **Symbolic-learning baseline:** a small ILP or program-synthesis method where practical.
- **Optional neural baseline:** performance reference only, not a Rebirth component.

Do not use a deliberately weak baseline. Record implementation, compute budget, and tuning effort.

## Phase 2 — Prototype each architecture separately

### RAE
- Store procedures in an inspectable library.
- Allow execution, composition, revision, and deletion.
- Track evidence and usage for every procedure.
- Test whether repeated compositions become reusable abstractions.

### CTE
- Store observations as event records.
- Separate observations from inferred causes.
- Maintain competing causal hypotheses.
- Allow interventions and counterfactual predictions.
- Record prediction accuracy before and after each intervention.

### TPE
- Store goals, unknowns, contradictions, and missing information as tensions.
- Track dependencies, estimated cost, importance, and resolution tests.
- Compare scheduling with fixed and greedy approaches.
- Track whether important problems remain unresolved.

## Phase 3 — Test generalization

Use strict train/test separation.
- Train on individual operations, test compositions not seen during training.
- Train in one grid layout, test in a changed layout with the same underlying rules.
- Train on some causal mechanisms, test different combinations.
- Add a new operation and measure whether old skills remain useful.

A system that repeats training examples has learned less than one that recombines experience into a valid new solution.

## Phase 4 — Test continual learning

Run sequences of tasks rather than isolated tasks.

Measure:
- Retention of earlier skills.
- Ability to learn a new skill.
- Damage to previous skills after an update.
- Ability to correct a false rule.
- Memory growth over time.
- Whether old structures can be safely removed or compressed.

Save checkpoints so each structural change can be inspected and rolled back.

## Phase 5 — Test resource efficiency

Use the same hardware and comparable budgets for every system. Record wall-clock time, CPU time if available, peak RAM, candidate structures tested, environment interactions, persistent memory size, search expansions or rule matches, and training/evaluation time separately.

Do not compare systems using only parameter counts. A rule engine, causal graph, and vector model store different kinds of information.

## Required metrics

| Metric | What it measures |
|---|---|
| Training success | Performance on experiences used for learning |
| Held-out success | Performance on unseen examples |
| Compositional generalization | Success on new combinations of known parts |
| Sample efficiency | Experience needed to reach a defined score |
| Continual retention | Whether earlier abilities survive later learning |
| Adaptation speed | How quickly the system corrects after a rule changes |
| Memory footprint | Persistent storage required |
| Compute cost | Time and processing required |
| Interpretability | Whether a solution can be traced through explicit structures |
| Robustness | Performance under noise or small environment changes |

## Experimental controls

- Run multiple random seeds when randomness exists.
- Keep training data and environment versions fixed.
- Use the same interaction and compute budgets.
- Report failed runs, not only the best run.
- Separate architecture code from task-specific shortcuts.
- Keep the evaluator hidden from the learner where possible.
- Log every learned structural change.
- Test on held-out tasks designed after the system is frozen.

## What would count as a meaningful result?

A promising result is not simply that an agent solves a toy task. It should show a repeatable advantage over a reasonable baseline on at least one important dimension: fewer examples needed, better compositional transfer, lower memory use, faster adaptation, more interpretable solutions, or better continual retention.

The improvement must not come from giving the architecture more task-specific code or a larger search budget.

## Initial build order

1. Define a shared toy environment and reproducible evaluator.
2. Implement lookup and fixed-rule baselines.
3. Implement one minimal RAE procedure library.
4. Implement a minimal CTE event store and causal hypothesis tester.
5. Implement a TPE agenda and scheduler.
6. Run the same tasks and budgets across all three.
7. Use results to decide which mechanism deserves deeper development.

## Status

This roadmap is proposed, not yet implemented. No benchmark scores or claims of trained intelligence should be reported until reproducible runs have been completed.
