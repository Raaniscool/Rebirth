# 07 — Self-Organizing AI

**Rebirth AI 2**
**Research status:** exploratory design. Session 05 compares reaction networks, cellular automata, stigmergy, and decentralized digital evolution. Document 18 supersedes the early graph-substrate preference: no substrate is selected; compare local, spatial, and stigmergic alternatives plus fixed/random/centralized controls. No implementation is approved.
**Core question:** Can useful computational structures arise and adapt through local interactions among simple components, without a central controller assembling the whole system?

**Current research direction:** none selected. Compare reaction graphs, spatial/morphogenetic systems, and stigmergic substrates under matched tasks and budgets. Include classifier-system/bucket-brigade credit as a prior-art baseline; see [15-self-organizing-deep-dive.md](15-self-organizing-deep-dive.md).

A critical distinction: self-organization, pattern formation, self-maintenance, adaptation, and learning are not interchangeable. A system can form complex patterns without learning. Rebirth must demonstrate persistent improvement on held-out tasks.

## 1. What this AI is

The Self-Organizing AI should begin as a population of small computational units. Each unit has a limited local state and can interact with nearby or connected units through simple rules.

The system's larger organization is not fully specified in advance. Components can connect, exchange information, transform, divide into specialized roles, or form persistent groups. Feedback from task outcomes can change which interactions are retained or repeated.

The aim is to learn useful organization from local experience, not merely to simulate cells for visual effect.

## 2. What prior research already demonstrates

### Artificial chemistry

Dittrich, Ziegler, and Banzhaf's 2001 review describes artificial chemistries as computational systems inspired by chemical reactions. A useful formal model has three parts:
- a set of possible components or molecules;
- reaction rules describing how components interact;
- an algorithm specifying the reaction environment and how rules are applied.

Artificial chemistry has been explored for modeling, information processing, and optimization. The components do not have to be literal molecules; they can be symbols, strings, data structures, or other computational objects.

This is a strong foundation for a Rebirth design, but it is not itself an AI architecture. A reaction system can produce complex dynamics without learning a useful task.

### Morphogenetic and membrane systems

Smolka et al. (2020) describe M systems that model self-assembly, controlled growth, homeostasis, self-healing, and self-reproduction. The work discusses membrane computing and spatial organization, and introduces Cytos, a simulator for experimenting with morphogenetic systems.

This suggests useful ideas:
- compartments can isolate local processes;
- geometry and position can matter;
- local interactions can generate global organization;
- robustness and repair can be studied experimentally.

Computational universality does not imply intelligence. A universal computational substrate can represent any program in principle while still being hard to program, train, or direct toward useful behavior.

### Digital evolution

Avida is a platform in which self-replicating computer programs evolve in a user-defined environment. Digital organisms have instruction sequences and a virtual CPU. Evolution depends on replication, heritable variation, and differential success while organisms compete for limited resources such as memory and processing time.

Avida is valuable as a research environment for observing long-run adaptation and interactions. But evolving replicators are not automatically general-purpose learners. Rebirth should borrow its discipline around heredity, variation, resource limits, and reproducibility without assuming that selection alone creates broad cognition.

### Measuring open-ended evolution

The MODES toolbox proposes measurable hallmarks such as change potential, novelty potential, complexity potential, and ecological potential. Later work continues to debate how open-endedness should be defined and detected. A 2024 paper on Tokyo Type 1 open-ended evolution proposes a structured procedure for analyzing ongoing adaptive novelty and complexity growth.

This matters because a system that keeps growing, changing, or generating random structures is not necessarily becoming more capable. We need measures tied to useful function, not novelty or complexity alone.

### Research references
See [R26] through [R31] in the bibliography.

## 3. What Rebirth should make different

A Rebirth implementation should connect self-organization to demonstrable learning.

The central hypothesis is:

**Local components can develop persistent, useful computational organizations when they interact under bounded resources and receive feedback that is linked to their contribution to successful outcomes.**

This hypothesis has several hard parts:
- How does useful feedback reach the components that contributed to an outcome?
- How are stable structures retained without freezing adaptation?
- How can the system generate genuinely new interactions?
- How does it prevent uncontrolled growth?
- How can emergent structures be interpreted and tested?

## 4. Proposed internal design

### A. Components

Each component is a small typed state machine or symbolic process with:
- a local state;
- input and output ports;
- a small set of permitted local actions;
- interaction compatibility rules;
- a resource cost;
- a record of recent interactions and outcomes.

Avoid calling components neurons. They are not weighted units in a learned network.

### B. Environment or reaction vessel

The vessel defines:
- which components can encounter one another;
- whether interactions are spatial, graph-based, or scheduled;
- finite memory and processing resources;
- environmental inputs;
- task outcomes and feedback;
- rules for component creation, removal, or containment.

The scheduler is part of the computational substrate, not a hidden intelligent central planner. We should keep its role simple and document it.

### C. Local reactions

A reaction takes compatible inputs and produces a state change, a new component, a connection, or an output. The first version should use a safe, typed reaction language rather than arbitrary code execution.

### D. Feedback and adaptation

A promising design experiment is to let task feedback leave local traces along the interactions involved in producing an output. Useful traces can strengthen the future selection of those interactions; weak, contradictory, or old traces can fade.

This is a proposed credit-assignment mechanism, not an established result. Compare it with:
- uniform reinforcement of all active interactions;
- reinforcement only of the final interaction;
- a global task score;
- no adaptation at all.

If the trace mechanism works, it may let a decentralized system preserve useful chains without a central controller deciding every internal update.

### E. Growth, specialization, and homeostasis

Allow structures to:
- form stable groups;
- specialize through repeated patterns of use;
- split when one component is overloaded with distinct functions;
- merge when two structures repeatedly cooperate;
- weaken or dissolve when unused or harmful;
- restore a previous stable state after damaging changes.

All growth must be bounded by explicit memory, processing, and population budgets.

## 5. Early experiment hypothesis (not approved)

**Candidate experiment name:** SO-0

**Candidate environment:** a small graph-based reaction world rather than a large biological simulation. This is the current lead substrate, not a final decision; cellular and stigmergic alternatives must be compared first.

**Task:** transform input symbol sequences into outputs using a small set of local operations. The system starts with a minimal population of components and a small reaction vocabulary. It is not handed a complete pipeline.

Test whether the population forms stable interaction chains or groups that solve tasks and whether those structures transfer to new inputs.

Compare:
1. a fixed local-reaction system with no adaptation;
2. a random interaction population;
3. a hand-designed central pipeline;
4. a self-organizing population with local feedback traces;
5. a population with the same total resources but no component creation or reorganization.

The experiment should reveal whether local structural adaptation adds anything beyond the scheduler and initial reaction rules.

## 6. Measurements

- task success on unseen inputs;
- number and diversity of stable functional structures;
- reuse of structures across tasks;
- number of new connections, components, splits, and merges;
- useful novelty versus random novelty;
- time to recover after components are removed or rules change;
- robustness to noise and partial component loss;
- memory and compute use;
- population stability and resource leakage;
- dependency on any central scheduling decisions.

Use open-ended evolution metrics as diagnostics, but do not use increasing complexity as the main success metric.

## 7. Main failure modes

- **Complexity without capability:** the system grows complicated but does not solve more tasks.
- **Runaway population:** local reactions continually create new components.
- **Deadlock:** components wait for interactions that never become available.
- **Reinforcement collapse:** early successful reactions dominate and prevent exploration.
- **Credit-assignment failure:** feedback strengthens irrelevant interactions.
- **No stable memory:** useful structures dissolve before they can be reused.
- **No semantic transfer:** structures work only in the exact environment where they emerged.
- **Hidden central control:** the scheduler or task evaluator effectively performs the intelligence.

## 8. Open research questions

1. What is the smallest component capable of participating in useful computation?
2. Should components be spatial, graph-connected, or interact through a shared medium?
3. Can a useful module emerge from local interactions without directly encoding that module?
4. Can a system maintain stable structures and still adapt?
5. How can feedback be assigned locally without a neural gradient?
6. Can specialization and division of labor emerge under limited resources?
7. Can the system recover from the loss of a useful component?
8. How can we distinguish useful self-organization from random complexity?

## 9. Current assessment

This remains the most experimentally uncertain Rebirth track. Artificial chemistry, cellular automata, stigmergy, and embodied evolution provide real foundations, but none automatically solves the central problem: how local interactions produce persistent, task-useful adaptation.

The most difficult unresolved issue is local credit assignment. A system may solve a task through a long chain of interactions, but it is not yet clear how components should know which local changes contributed to success without receiving a central global reward.

**Research status:** see [15-self-organizing-deep-dive.md](15-self-organizing-deep-dive.md). No substrate has been selected. A custom simulator is likely required, but the substrate and local-credit mechanism must first be compared against fixed, random, centralized, and classifier-system baselines.

**Next research decision:** study component and reaction representations, compare local credit-assignment mechanisms, and challenge the graph-based candidate against cellular and stigmergic alternatives. Do not begin implementation until the research-first approval gate is met.
