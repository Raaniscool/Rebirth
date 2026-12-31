# 03 — Rebirth Opportunities and Novelty Checks

**Historical research note:** this document records early opportunity hypotheses. Novelty claims and architecture choices must follow the later four-track review in documents 14–20 and the current experimental roadmap.

## Standard for novelty

A new name, a new combination of known modules, or a new software implementation is not automatically a new AI architecture. A strong proposal should identify:
1. A distinct computational primitive or organization.
2. A learning mechanism that changes the system through experience.
3. A reason the mechanism should help beyond an existing baseline.
4. A measurable prediction.
5. Prior work closest to the proposal.
6. What result would show the proposal is not useful.

The ideas below are candidates for investigation. Their names are provisional.

## Candidate A — RAE: Reactive Adaptive Ecosystem

### Initial concept
Many small computational structures ("reactors") recognize situations, perform operations, and interact with other structures. Useful structures persist, combine, specialize, or become easier to select. Unhelpful structures can be revised or removed.

### Closest existing research
Production systems, cognitive architectures, inductive logic programming, genetic programming, artificial chemistry, and self-organizing systems.

### Possible distinction to investigate
Do not stop at a population of condition-action rules. Investigate a system in which:
- Structures compose into larger executable structures.
- The system invents an intermediate primitive when repeated compositions occur.
- Structural changes are incremental and evaluated from individual experiences.
- Usefulness includes transfer to multiple tasks, not only score on one task.
- Harmful changes can be rolled back or quarantined.

### Hypothesis
A bounded ecosystem of composable procedures can acquire and reuse skills with less training data than a search system that starts over for each task.

### First experiment
Learn 10–20 small operations in a toy environment; test whether the system invents reusable combinations for held-out tasks. Compare a fixed rule library, a basic ILP or program-search baseline, and an adaptive library.

### Failure signs
- Structure count grows without increased task coverage.
- It memorizes each task separately.
- Reuse makes performance worse.
- Search cost grows faster than its benefit.

## Candidate B — CTE: Causal Timeline Engine

### Initial concept
Experience is stored as events and state changes. The system builds and revises candidate causal explanations, then simulates what might happen under alternative actions or conditions.

### Closest existing research
Causal discovery, structural causal models, event-based memory, model-based planning, and scientific discovery systems.

### Possible distinction to investigate
- Store observations separately from inferences.
- Maintain multiple causal explanations when evidence is ambiguous.
- Track assumptions and possible hidden variables.
- Choose interventions that separate competing explanations.
- Use counterfactual simulation while labeling it as a model-based estimate.

### Hypothesis
An agent that actively selects informative interventions can learn reusable causal models more reliably than an agent that only records passive sequences.

### First experiment
Create a small world with objects, switches, barriers, and hidden causal dependencies. Let the agent observe and intervene. Measure interactions required to identify causal rules, then test on unseen combinations.

### Failure signs
- It treats co-occurrence as causation.
- It cannot distinguish explanations that make different predictions.
- It learns the training setup but fails after a small environment change.
- Its simulations are not calibrated against actual outcomes.

## Candidate C — TPE: Tension-Powered Engine

### Initial concept
The system tracks unresolved goals, contradictions, uncertainties, and missing information as active "tensions." It allocates limited processing resources to resolve them.

### Closest existing research
Goal and agenda management in cognitive architectures, SOAR's impasse-driven subgoals, blackboard systems, attention and resource allocation, and active learning.

### Possible distinction to investigate
- Different types of unresolved tension can create or remove one another.
- The system learns which investigations tend to unlock other problems.
- Tensions can recruit independent specialized solvers through a shared workspace.
- The system learns when to stop investigating and act.
- It detects when its own priority scheme repeatedly neglects important problems.

### Hypothesis
A learned, dependency-aware tension economy can allocate limited computation more effectively than a fixed priority queue or hand-written agenda.

### First experiment
Use a multi-stage puzzle with a limited compute budget and simultaneous unknowns. Compare fixed priority, greedy uncertainty reduction, and learned tension scheduling.

### Failure signs
- The agent endlessly investigates without acting.
- Some tensions never receive attention.
- The priority mechanism optimizes its score instead of solving the task.
- Scheduling overhead exceeds work saved.

## Additional directions

### D — Morphogenic Intelligence
A computational system whose structure grows or reorganizes through local developmental rules.

**Prior-art warning:** morphogenetic systems, membrane computing, self-assembly, and developmental computation already exist. The research question is whether a developmental process can produce useful reusable cognitive components, not merely spatial patterns.

### E — Possibility Intelligence
A system that keeps multiple candidate world models or explanations alive, tests predictions, and uses evidence to update or eliminate them.

**Prior-art warning:** hypothesis search, Bayesian model comparison, planning, and causal reasoning already cover many parts of this idea. A distinctive version needs a new way to represent or generate models, or a clearly better resource-allocation method.

### F — Symbiotic Intelligence
Independent problem-solving processes coordinate through a shared medium that stores traces of previous work.

**Prior-art warning:** multi-agent systems, blackboard architectures, stigmergy, and swarm intelligence are close relatives. The opportunity is to discover whether shared traces can create useful division of cognitive labor with low communication overhead.

## More radical target: architecture discovery itself

A long-term direction is to build an agent that can discover and revise its own computational organization, not merely learn task solutions.

A cautious experimental formulation:
- Begin with a small set of generic operations and a safe, inspectable representation language.
- Let the system construct procedures from those operations.
- Let it test procedures in an environment.
- Record which structures help, harm, or transfer.
- Allow it to create higher-level reusable operations from successful compositions.
- Constrain resources and preserve rollback.
- Compare it with fixed-architecture systems.

This is not architecture from absolutely nothing. The primitive operations, evaluator, environment interface, and resource limits are still designed by us. The question is how much higher-level organization can be learned rather than manually specified.

## Key research questions
1. Can the system invent useful abstractions, not only task-specific procedures?
2. Can it discover when apparently different tasks share a common solution structure?
3. Can it revise an abstraction after a counterexample without destroying prior skills?
4. Can it decide which experiences deserve long-term storage?
5. Can it choose experiments that distinguish competing hypotheses?
6. Can it become more efficient as it learns, rather than simply larger?
7. Can it explain answers using traces of structures, memories, and tests?
8. Can it keep improving under fixed memory and compute budgets?

## Current assessment

| Direction | Prior-art overlap | Research opportunity |
|---|---|---|
| RAE | High | Structural learning and reusable procedure discovery |
| CTE | High | Active causal experimentation and model revision |
| TPE | High | Learned resource allocation among interacting unresolved problems |
| Morphogenic | High | Development of functional computational structures |
| Possibility | High | Efficient generation and testing of multiple world models |
| Symbiotic | High | Distributed learning through persistent shared workspace |

No novelty verdict has been established. The next step is targeted related-work search for each precise mechanism.
