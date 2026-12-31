# 09 — Three-AI Research and Build Plan\n\n**Historical note:** this document predates Association AI and the four-track research-first plan. It is retained for provenance; it is not the current build order or implementation approval.

## 1. The three independent goals

| AI | Learns or discovers | Changes over time | Main test |
|---|---|---|---|
| Structural Learning AI | Concepts, abstractions, reusable procedures | Its internal knowledge library | Does prior learning make unseen tasks easier? |
| Self-Organizing AI | Functional groupings and local interaction patterns | Its population and interaction structure | Does useful organization emerge from local interactions? |
| Architecture Discovery AI | Complete computational blueprints and learning procedures | The design of candidate agents | Can search discover better agents than our manual designs? |

These are not three names for the same system. Keep their core learning loops independent.

## 2. Shared principles

- No neural network is permitted in the core implementation of any of the three.
- Use interpretable, versioned representations.
- Keep each system's learned state separate.
- Use a shared environment interface and benchmark harness.
- Give all systems comparable compute, memory, data, and interaction budgets.
- Record source code version, configuration, random seed, training examples, and test results for every run.
- Keep training, validation, and final test tasks separate.
- A successful toy experiment is evidence for that narrow mechanism only, not proof of general intelligence.

## 3. Shared benchmark suite

Start with simple deterministic tasks that can be generated automatically:

### A. Sequence transformations
Examples include reordering, filtering, grouping, and combining symbols. Held-out tests should combine familiar operations in unfamiliar sequences.

### B. Grid transformations and navigation
The environment should have visible state, a small action set, and reproducible rules. Use different layouts for training and testing.

### C. Causal toy environment
An agent can observe and intervene on switches, barriers, and objects. The hidden rules are known to the evaluator but not directly given to the agent.

### D. Continual learning stream
Present task families in sequence. Measure whether later learning damages earlier abilities and whether the systems can correct false beliefs.

## 4. Fair baselines

- Lookup/memorization baseline.
- Fixed-rule or fixed-procedure baseline.
- Search-only baseline with no persistent learning.
- A suitable established symbolic or program-learning baseline.
- Optional neural model as an external performance reference only. Never include it inside the three Rebirth architectures.

Do not compare against deliberately weak baselines. Document tuning and resource budgets.

## 5. Shared measurements

| Metric | Why it matters |
|---|---|
| Held-out accuracy/success | Detects memorization |
| Compositional generalization | Detects reusable learning |
| Samples to target performance | Measures learning efficiency |
| Adaptation after rule changes | Measures learning from new experience |
| Continual retention | Detects destructive updates |
| Memory footprint | Measures persistent storage |
| Runtime and peak RAM | Measures feasibility |
| Robustness | Detects brittle solutions |
| Structural diversity | Helps assess self-organization and architecture search |
| Interpretability | Lets us inspect the actual learned mechanism |

## 6. Development order

### Stage 1 — Foundation
Specify the benchmark interface, task generators, evaluator, run logger, and common resource accounting. No architecture should be tuned to hidden test data.

### Stage 2 — First independent prototypes
- Structural Learning AI: procedure library and abstraction discovery.
- Self-Organizing AI: local reaction simulator and bounded structural adaptation.
- Architecture Discovery AI: architecture description language and candidate evaluator.

### Stage 3 — Controlled comparison
Run each against baselines on the same task families and budgets. Do not force the systems to share a representation.

### Stage 4 — Improve the weakest mechanism
Use failure analysis to revise one mechanism at a time. Preserve old checkpoints so the impact of each change is measurable.

### Stage 5 — Investigate combinations
Only after independent experiments, test whether:
- structural abstractions can become components in the self-organizing system;
- self-organizing populations can generate candidate structures for the architecture discoverer;
- the architecture discoverer can search over structural-learning or self-organization update rules.

These are later hypotheses, not design assumptions.

## 7. What each AI must prove before scaling

### Structural Learning AI
It must learn abstractions that transfer to unseen combinations and measurably reduce future search or data requirements.

### Self-Organizing AI
It must form useful and stable structures from local interactions, and the benefit must exceed fixed and random interaction baselines.

### Architecture Discovery AI
It must discover reproducible candidate blueprints that outperform manual or search baselines on held-out tasks under equal budgets.

## 8. What not to claim

Do not claim that:
- complexity growth proves intelligence;
- a system is entirely new because it has a new name;
- no neural networks are involved if the generator or core search policy uses them;
- a program that solves one toy task has general reasoning;
- a candidate discovered by search is better without repeated held-out evaluation.

## 9. Immediate next step

Continue the research-first program in [12-research-first-program.md](12-research-first-program.md). Do not begin implementation solely because Structural Learning has a comparatively clear first experiment. Each of the four AIs must first have a defensible architecture, learning-loop specification, trainer decision, benchmarks, baselines, resource estimate, and design-challenge review.
