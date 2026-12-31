# Rebirth Research

Research and design notes for five distinct experimental AI architectures. Structural Learning, Self-Organizing, and Architecture Discovery have strict non-neural core requirements. Association AI and Adaptive Compression AI remain open to evidence-based architectural choices. A conventional neural network is a separate benchmark baseline, not a sixth experimental architecture.

## The five Rebirth AIs

| AI | Main question | What it learns or develops |
|---|---|---|
| **Structural Learning AI** | Can a system discover reusable concepts and procedures from experience? | A growing library of executable abstractions and mechanisms |
| **Self-Organizing AI** | Can useful computational organization emerge and adapt through local interactions? | Functional structures, interaction patterns, and locally maintained organization |
| **Architecture Discovery AI** | Can a system discover new ways to compute and learn? | Candidate algorithms and complete computational blueprints |
| **Association AI** | Can a system discover and use relationships among words, concepts, events, and language structures? | A contextual network or other representation of associations and language patterns |
| **Adaptive Compression AI** | Can a system preserve and use useful information with exceptionally low resource requirements? | Compact representations, memory structures, and resource-efficient learning mechanisms |

A conventional neural network is maintained as a separate benchmark baseline. It is not a sixth experimental architecture. These are independent research tracks with separate learning loops. Shared benchmarks and logging are acceptable; a hidden shared learning engine is not assumed.

## Research principles

1. Separate prior art from Rebirth hypotheses. A new name is not evidence of novelty.
2. Describe mechanisms precisely: units, state, operations, learning, memory, control, and resource costs.
3. Research and compare alternative designs before implementation, while allowing bounded falsification experiments and technical spikes.
4. Measure learning and generalization, not just task performance or structural complexity.
5. Keep the core of Structural Learning, Self-Organizing, and Architecture Discovery free from conventional neural layers trained through learned connection weights or backpropagation. Neural baselines may be used for comparison.
6. Association AI and Adaptive Compression AI are not restricted to neural or non-neural approaches; their architectures must be chosen by research and fair comparison.
7. Treat trainers as experimental instruments. They must not leak hidden rules or directly construct the capability being tested.
8. Keep source links, corpus provenance, experiment configurations, failures, and decisions traceable.
9. Prefer small, reproducible, CPU-friendly experiments before increasing model or system scale.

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
| [12-research-first-program.md](12-research-first-program.md) | Research-before-implementation program for the original four tracks |
| [13-research-audit-and-open-problems.md](13-research-audit-and-open-problems.md) | Evidence audit and unresolved questions |
| [14-structural-learning-deep-dive.md](14-structural-learning-deep-dive.md) | Structural Learning candidate architectures and trainer research |
| [15-self-organizing-deep-dive.md](15-self-organizing-deep-dive.md) | Self-Organizing substrates, adaptation mechanisms, and trainer research |
| [16-architecture-discovery-deep-dive.md](16-architecture-discovery-deep-dive.md) | Architecture Discovery representations, search methods, and trainer research |
| [17-association-ai-deep-dive.md](17-association-ai-deep-dive.md) | Association AI models, language learning, evaluation, and 200 MB corpus strategy |
| [18-cross-architecture-design-challenge.md](18-cross-architecture-design-challenge.md) | Critical comparison of the original four leading designs, simpler alternatives, failure risks, and next experiments |
| [19-mech0-experimental-spec.md](19-mech0-experimental-spec.md) | MECH-0 protocol, candidate language, evaluation splits, controls, and preregistered pass criteria |
| [20-mech0-pilot-results.md](20-mech0-pilot-results.md) | Exploratory and confirmatory MECH-0 results, limitations, and next experiments |
| [21-cross-domain-concept-reuse.md](21-cross-domain-concept-reuse.md) | Initial MECH-1 task proposal; its design choices are tightened by document 22 |
| [22-mech1-prior-art-and-experiment-protocol.md](22-mech1-prior-art-and-experiment-protocol.md) | Session 10 prior-art audit, controlled MECH-1 protocol, baselines, costs, ablations, and readiness decision |
| [23-mech1-candidate-language-and-environment-api.md](23-mech1-candidate-language-and-environment-api.md) | Session 11 candidate relational language, predicate mapping, environment/learner API, resource accounting, and coding readiness gate |
| [24-mech1-environment-generators-and-candidate-search.md](24-mech1-environment-generators-and-candidate-search.md) | Session 12 initial electrical, fluid, and access environment schemas; topology generation; candidate search bounds; and mapping procedure |
| [25-mech1-technical-design-audit-and-prototype-readiness.md](25-mech1-technical-design-audit-and-prototype-readiness.md) | Session 13 audit correcting task identifiability, labels, candidate-language limits, search complexity, mapping assumptions, evaluator semantics, and technical-spike acceptance tests |

## Current status

**Research stage:** active. The five experimental architectures are not all implementation-ready. Bounded falsification experiments and technical spikes are permitted before full-architecture approval when they have explicit hypotheses, matched budgets, and locked evaluation. MECH-0 is the first Structural Learning falsification pilot; its confirmation supports only the fixed 48-hypothesis task, not open-ended concept invention. The cross-architecture design challenge (document 18) found the original four leading designs provisional. Adaptive Compression AI is a fifth experimental track added later and requires its own research program.

Structural Learning's MECH-1 now has a formal candidate language and environment API contract in document 23, plus detailed domain generators and bounded candidate-search design in document 24. It is ready for a narrow technical spike covering the generators, serialization, and finite rule evaluator, not yet for a full learner or confirmatory experiment. Candidate-search budgets, mapping behavior, and baseline feasibility still require development testing. Self-Organizing must compare substrates and local adaptation against fixed, random, and centralized controls. Architecture Discovery must compare program, graph, and grammar representations and justify its search method before defaulting to quality-diversity. Association must begin with sparse distributional baselines and add graph, context, and language modules only when ablations justify them. The 200 MB human-authored English corpus has not yet been assembled; its sourcing and acceptance process remains a research task. Adaptive Compression needs a focused comparison of compact memory and learning mechanisms, including simple non-neural baselines and neural alternatives where appropriate.

All designs are hypotheses until tested. Research claims should be traceable to sources, and a successful toy experiment should be described only as evidence for that specific capability. MECH-0's protocol and results are in documents 19–20; Sessions 10–13's MECH-1 research is in documents 22–25. Document 25 is the controlling v1 technical-design specification where it conflicts with the earlier candidate details in documents 23–24. MECH-0's dependency-free code and reproducibility outputs are under [experiments/mech0/](../experiments/mech0/).

## Project question

Can five different computational approaches learn or develop useful capabilities through distinct mechanisms, and can we establish through controlled research and experiments where each approach succeeds, fails, and generalizes, compared with a conventional neural-network baseline?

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