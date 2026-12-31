# Rebirth Research

Research and design notes for three independent experimental AI architectures that avoid conventional neural-network layers and weight training as their core mechanism.

## The three Rebirth AIs

| AI | Main question | What it learns |
|---|---|---|
| **Structural Learning AI** | Can an AI discover reusable concepts and procedures from experience? | A growing library of executable abstractions |
| **Self-Organizing AI** | Can useful computational organization emerge from local interactions? | Functional structures, interaction patterns, and local rules |
| **Architecture Discovery AI** | Can an AI discover better ways to compute and learn? | Candidate algorithms and complete system blueprints |

These are separate systems with separate learning loops. They should share a benchmark harness, not a hidden common neural model.

## Research principles

1. Separate prior art from invention. A new name is not evidence of novelty.
2. Describe mechanisms precisely: units, state, operations, learning, memory, control, and resource costs.
3. Build the smallest falsifiable experiment.
4. Measure learning and generalization, not just task performance.
5. Do not assume intelligence emerges automatically. Self-organization requires a substrate, local rules, feedback, interaction, and a way for outcomes to affect future structure.
6. Keep neural methods out of core designs. Neural baselines may be used for comparison, but the three proposed architectures must not depend on neurons, neural layers, neural search policies, or backpropagation.

## Folder map

| File | Purpose |
|---|---|
| [01-field-map.md](01-field-map.md) | Existing non-neural and unconventional AI research |
| [02-mechanism-library.md](02-mechanism-library.md) | Reusable computational mechanisms |
| [03-rebirth-opportunities.md](03-rebirth-opportunities.md) | Initial ideas and novelty checks |
| [04-experimental-roadmap.md](04-experimental-roadmap.md) | Shared benchmark plan |
| [05-references.md](05-references.md) | Source bibliography |
| [06-structural-learning-ai.md](06-structural-learning-ai.md) | Focused research and proposed design for AI 1 |
| [07-self-organizing-ai.md](07-self-organizing-ai.md) | Focused research and proposed design for AI 2 |
| [08-architecture-discovery-ai.md](08-architecture-discovery-ai.md) | Focused research and proposed design for AI 3 |
| [09-three-ai-build-plan.md](09-three-ai-build-plan.md) | Differences, shared tests, and staged development |
| [10-learning-without-weight-updates.md](10-learning-without-weight-updates.md) | Research session on alternative learning mechanisms and a proposed first experiment |

## Current status

**Research stage:** focused literature review completed for the three tracks, followed by a mechanism-focused session on learning without neural weight updates. No architecture has been implemented or validated yet. These designs are research hypotheses, not established discoveries or claims of novelty.

## Project question

Can three different non-neural computational approaches learn useful representations, procedures, and internal organization from experience, and can we measure where each approach succeeds or fails?

## Vocabulary

- **Architecture:** organization of a computational system, including state, components, interactions, and control.
- **Representation:** how a system encodes what it knows or observes.
- **Learning rule:** procedure by which experience changes the system.
- **Self-organization:** global structure or behavior arising from local interactions.
- **Structural learning:** learning new reusable representations or procedures, not just filling a fixed memory.
- **Architecture discovery:** searching for changes to the computational method or system blueprint itself.
- **Open-endedness:** sustained production of novelty or complexity. Complexity growth alone is not enough to show useful intelligence.
- **Non-neural:** not built around artificial neurons and learned connection weights. It does not automatically mean non-mathematical, non-statistical, or non-learning.

The three AIs must be evaluated independently before we consider combining any mechanisms.
