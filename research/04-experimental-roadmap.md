# 04 — Experimental Roadmap for the Four Rebirth AIs

**Status:** Updated 2026-12-30. This replaces the original RAE/CTE/TPE roadmap. Earlier versions are historical notes, not the current build plan.

## 1. Research and experiment policy

Rebirth has four independent research tracks:

1. Structural Learning AI
2. Self-Organizing AI
3. Architecture Discovery AI
4. Association AI

A small, bounded research prototype is allowed before full architecture approval when it directly tests a falsifiable claim. Such a prototype is an experimental instrument, not approval to build the complete AI. Every experiment must state its hypothesis language, information and compute budgets, locked evaluation split, failure criteria, and limitations.

The first three AIs retain a strict non-neural core requirement. Association AI remains open to evidence-based neural and non-neural comparisons. Shared experiment logging and resource measurement are allowed; a shared hidden learning engine is not assumed.

## 2. Current experimental order

### Track A — Structural Learning: MECH-0

**Question:** Can a learner discover and reuse compact relational mechanisms from experience, and does active experiment selection reduce the observations needed?

The first pilot is specified in [19-mech0-experimental-spec.md](19-mech0-experimental-spec.md), implemented in [experiments/mech0/](../experiments/mech0/), and analyzed in [20-mech0-pilot-results.md](20-mech0-pilot-results.md).

The pilot tests selection among 48 explicit mechanism hypotheses. It does not yet test unrestricted predicate invention. The next proposed test is [MECH-1 cross-domain concept invention and reuse](21-cross-domain-concept-reuse.md), which must compare action-model learning, ILP predicate invention, transfer learning, and program-library baselines.

### Track B — Association: sparse count/PPMI baseline

**Question:** What useful word and context relationships can be recovered from a small, legally reviewed human-written text sample?

Begin with a small auditable text sample and transparent counts/PPMI. Keep this separate from the planned 200,000,000-byte corpus. Add graphs, word-sense handling, spreading activation, or generation only when held-out ablations justify them. Compare with established semantic-memory and never-ending information-extraction systems.

### Track C — Self-Organizing: local feedback test

**Question:** Can useful organization improve through local interactions without a central process assigning all credit?

Do not choose a substrate yet. Compare local environmental traces, local outcome propagation, classifier-system credit assignment, fixed rules, random controls, and centralized feedback. Separate self-organization from learning and task improvement.

### Track D — Architecture Discovery: candidate-language test

**Question:** Can a bounded search process discover complete executable agents that learn, rather than static programs that merely fit the training tasks?

Before building a search engine, specify the candidate architecture language, the candidate's inner learning loop, runtime isolation, and locked evaluation. Compare full programs, component graphs, and architecture grammars under matched search budgets.

## 3. Required controls for every experiment

- State exactly what the learner observes and what remains hidden.
- Separate environment generation from learner implementation.
- Use matched query, compute, and memory budgets.
- Include strong specialist baselines where appropriate.
- Use separate development, validation, and locked final tests.
- Run multiple seeds and report distributions, failures, and uncertainty.
- Track the size and complexity of learned structures, not just accuracy.
- Include ablations that remove each major mechanism.
- Do not claim novelty from a new name or from a single toy task.

## 4. Research readiness versus full implementation

A bounded pilot may be run to falsify one claim before an architecture passes its readiness gate. Full implementation still requires a defensible architecture specification, a complete learning procedure, fair baselines, trainer/evaluator design, resource budget, and evidence that the smallest experiments justify scaling.

## 5. Current status

- **Structural Learning:** MECH-0 pilot exists; active query selection is promising in one fixed grammar, but predicate invention and prior-art baselines remain open.
- **Self-Organizing:** no substrate selected; local credit assignment remains the central unresolved issue.
- **Architecture Discovery:** no candidate representation or search method selected.
- **Association:** count/PPMI is the first required baseline; the 200 MB corpus has not been assembled.

**Full implementation status:** all four AIs remain unapproved. The current roadmap prioritizes experiments that can reject or narrow weak hypotheses, rather than starting large implementations.
