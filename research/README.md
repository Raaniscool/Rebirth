# Rebirth Research

Research and design notes for four distinct experimental AI architectures. The first three have a strict non-neural core requirement. Association AI is a separate research track whose architecture remains open to evidence-based comparison.

## The four Rebirth AIs

| AI | Main question | What it learns or develops |
|---|---|---|
| **Structural Learning AI** | Can a system discover reusable concepts and procedures from experience? | A growing library of executable abstractions and mechanisms |
| **Self-Organizing AI** | Can useful computational organization emerge and adapt through local interactions? | Functional structures, interaction patterns, and locally maintained organization |
| **Architecture Discovery AI** | Can a system discover new ways to compute and learn? | Candidate algorithms and complete computational blueprints |
| **Association AI** | Can a system discover and use relationships among words, concepts, events, and language structures? | A contextual network or other representation of associations and language patterns |

These are independent research tracks with separate learning loops. Shared benchmarks and logging are acceptable; a hidden shared learning engine is not assumed.

## Research principles

1. Separate prior art from Rebirth hypotheses. A new name is not evidence of novelty.
2. Describe mechanisms precisely: units, state, operations, learning, memory, control, and resource costs.
3. Research and compare alternative designs before implementation.
4. Measure learning and generalization, not just task performance or structural complexity.
5. Keep the core of Structural Learning, Self-Organizing, and Architecture Discovery free from conventional neural layers trained through learned connection weights or backpropagation. Neural baselines may be used for comparison.
6. Association AI is not restricted to a neural or non-neural approach; its architecture must be chosen by research and fair comparison.
7. Treat trainers as experimental instruments. They must not leak hidden rules or directly construct the capability being tested.
8. Keep source links, corpus provenance, experiment configurations, failures, and decisions traceable.

## Folder map

| File | Purpose |
|---|---|
| [01-field-map.md](01-field-map.md) | Existing non-neural and unconventional AI research |
| [02-mechanism-library.md](02-mechanism-library.md) | Reusable computational mechanisms |
| [03-rebirth-opportunities.md](03-rebirth-opportunities.md) | Initial ideas and novelty checks |
| [04-experimental-roadmap.md](04-experimental-roadmap.md) | Shared benchmark plan |
| [05-references.md](05-references.md) | Source bibliography |
| [06-structural-learning-ai.md](06-structural-learning-ai.md) | Structural Learning initial research |
| [07-self-organizing-ai.md](07-self-organizing-ai.md) | Self-Organizing initial research and evolving status |
| [08-architecture-discovery-ai.md](08-architecture-discovery-ai.md) | Architecture Discovery initial research |
| [09-three-ai-build-plan.md](09-three-ai-build-plan.md) | Original three-track comparison and benchmark plan |
| [10-learning-without-weight-updates.md](10-learning-without-weight-updates.md) | Research on alternative learning mechanisms |
| [11-association-ai.md](11-association-ai.md) | Association AI architecture and corpus-learning hypotheses |
| [12-research-first-program.md](12-research-first-program.md) | Research-before-implementation program for all four AIs |
| [13-research-audit-and-open-problems.md](13-research-audit-and-open-problems.md) | Evidence audit and unresolved questions |
| [14-structural-learning-deep-dive.md](14-structural-learning-deep-dive.md) | Structural Learning candidate architectures and trainer research |
| [15-self-organizing-deep-dive.md](15-self-organizing-deep-dive.md) | Self-Organizing substrates, adaptation mechanisms, and trainer research |
| [16-architecture-discovery-deep-dive.md](16-architecture-discovery-deep-dive.md) | Architecture Discovery representations, search methods, and trainer research |
| [17-association-ai-deep-dive.md](17-association-ai-deep-dive.md) | Association AI models, language learning, evaluation, and 200 MB corpus strategy |
| [18-cross-architecture-design-challenge.md](18-cross-architecture-design-challenge.md) | Critical comparison of all four leading designs, simpler alternatives, failure risks, and next experiments |
| [19-mech0-experimental-spec.md](19-mech0-experimental-spec.md) | MECH-0 protocol, candidate language, evaluation splits, controls, and preregistered pass criteria |
| [20-mech0-pilot-results.md](20-mech0-pilot-results.md) | Exploratory and confirmatory MECH-0 results, limitations, and next experiments |
| [21-cross-domain-concept-reuse.md](21-cross-domain-concept-reuse.md) | Initial MECH-1 task proposal; its design choices are tightened by document 22 |
| [22-mech1-prior-art-and-experiment-protocol.md](22-mech1-prior-art-and-experiment-protocol.md) | Session 10 prior-art audit, controlled MECH-1 protocol, baselines, costs, ablations, and readiness decision |

## Current status

**Research stage:** active. The four architectures are not implementation-ready. Bounded falsification experiments are permitted before full-architecture approval when they have explicit hypotheses, matched budgets, and locked evaluation. MECH-0 is the first such pilot; its confirmation supports only the fixed 48-hypothesis task, not open-ended concept invention. The cross-architecture design challenge (document 18) found that all four leading designs remain provisional. Structural Learning must compare active and passive synthesis, mechanism languages, and specialist symbolic baselines. Self-Organizing must compare substrates and local adaptation against fixed, random, and centralized controls. Architecture Discovery must compare program, graph, and grammar representations and justify its search method before defaulting to quality-diversity. Association must begin with sparse distributional baselines and add graph, context, and language modules only when ablations justify them. The 200 MB human-authored English corpus has not yet been assembled; its sourcing and acceptance process remains a research task.

All designs are hypotheses until tested. Research claims should be traceable to sources, and a successful toy experiment should be described only as evidence for that specific capability. MECH-0's protocol and results are in documents 19–20; Session 10's MECH-1 protocol is in document 22. MECH-1 is still not ready to code: concept invention must be separated from active query selection, predicate mapping must be learned and costed, and specialist baselines must be compared. MECH-0's dependency-free code and reproducibility outputs are under [experiments/mech0/](../experiments/mech0/).

## Project question

Can four different computational approaches learn or develop useful capabilities through distinct mechanisms, and can we establish through controlled research and experiments where each approach succeeds, fails, and generalizes?

## Vocabulary

- **Architecture:** organization of a computational system, including state, components, interactions, and control.
- **Representation:** how a system encodes what it knows or observes.
- **Learning rule:** procedure by which experience changes the system.
- **Self-organization:** global structure or behavior arising from local interactions.
- **Structural learning:** discovering reusable representations, mechanisms, or procedures.
- **Architecture discovery:** searching for changes to the computational method or system blueprint itself.
- **Open-endedness:** sustained production of novelty or complexity. Complexity growth alone is not enough to show useful intelligence.
- **Non-neural:** not built around artificial neurons and learned connection weights. It does not automatically mean non-mathematical, non-statistical, or non-learning.

Each AI must be evaluated independently before we consider combining mechanisms.
