# 15 — Self-Organizing AI Deep Dive: Substrates, Adaptation, and Useful Emergence

**Research session:** 05  
**Status:** Historical candidate comparison. Its early substrate preference is provisional and is superseded by document 18's instruction to compare alternatives. No implementation is approved.  
**Question:** Can a computational system develop useful, persistent, and adaptable organization through local interactions among its own components, without a central controller directly assembling or updating the whole structure?

## 1. Executive conclusion

Self-organization is not automatically learning. A system may form stable patterns, clusters, or complex dynamics while never becoming better at a task. Rebirth must test whether local interactions create persistent computational organization that improves performance on unfamiliar situations.

The research identifies four candidate families:

1. **Artificial Chemistry / Reaction Network:** components and resources interact through local reaction rules. The system may develop self-maintaining organizations and specialized interacting groups.
2. **Cellular Automaton / Morphogenetic Substrate:** simple cells update from local neighborhoods, producing distributed patterns and collective computation.
3. **Stigmergic Component System:** components coordinate indirectly by modifying a shared environment that stores traces, creating distributed memory and coordination.
4. **Decentralized Digital Evolution:** components or agents adapt online through local reproduction, variation, exchange, and selection rather than a central evolutionary controller.

These are not necessarily mutually exclusive. They describe different computational substrates and adaptation mechanisms. We should not combine all four immediately.

**Current leading research direction:** investigate a graph-based local-interaction reaction system with an optional shared environmental trace layer. The initial system should use fixed, inspectable primitive interactions; later experiments can add local structural adaptation. Decentralized reproduction and mutation should be a separate experimental extension, not a required part of the first architecture.

This is a candidate direction, not a final selection. The strongest unresolved question is how to give components useful local feedback about their contribution to a global computation without introducing a central controller that performs the learning.

## 2. Define self-organization precisely enough to test

Self-organization is used across physics, chemistry, biology, computer science, robotics, and artificial life. A recent review emphasizes that the term is often overextended and that whether it is a useful description depends on the scale and function being studied. A pragmatic description is that elements interact to produce a global function or behavior, rather than simply executing independent pieces assigned by a central system. See [R76].

For Rebirth, the following terms must remain separate:

### 2.1 Pattern formation

Local interactions produce a global pattern, such as clustering, synchronization, stripes, or a stable arrangement.

This shows that a system has collective dynamics. It does not by itself show learning, memory, or task intelligence.

### 2.2 Self-organization

The system's internal interactions produce or maintain a global organization without an external controller explicitly specifying every part of that organization.

We must state the system boundary. A simulator, scheduler, or evolution algorithm outside the components may still be centrally designing the system even if the final deployed behavior appears decentralized.

### 2.3 Self-maintenance

The system sustains its own organization by continually recreating or replacing the resources and interactions it needs.

Chemical Organization Theory describes organizations through closure and self-maintenance: the organization can continue producing the resources that constitute it. This is useful for studying persistence and resilience, but self-maintenance is not the same as learning a task. See [R77].

### 2.4 Adaptation

The system changes its behavior or organization in response to experience or environmental change, and the change has a lasting effect on future behavior.

Adaptation must be evaluated by comparing performance before and after the change on controlled and held-out situations.

### 2.5 Learning

For the first Rebirth research stage, operationally define learning as:

**Experience causes a persistent change in the system's internal state, organization, or interaction dynamics that improves future performance on relevant situations, including situations not directly encountered during the experience that produced the change.**

This definition is deliberately testable. It does not claim that this is the only valid definition of learning.

### 2.6 Evolution

A population changes across generations through heritable variation and differential reproduction or survival. Evolution can be part of a learning architecture, but it is distinct from within-lifetime adaptation.

A system can:
- self-organize without learning;
- learn during its lifetime without reproducing;
- evolve across generations without acquiring useful general skills;
- combine these mechanisms.

Every Rebirth experiment must name which process is being tested.

## 3. Research family A — Artificial chemistry and reaction networks

### 3.1 Basic model

An artificial chemistry can be described using three ingredients:
- a set of possible components or resources;
- reaction rules that transform compatible inputs into outputs;
- an execution environment or reaction vessel that determines how reactions occur.

The components need not be literal chemicals. They can be symbols, typed data structures, computational processes, or other objects.

A reaction may be represented abstractly as:

A + B → C + D

A rule can consume, produce, preserve, or transform resources. A reaction network is the collection of available reactions and the resources they can affect. See [R26] and [R77].

### 3.2 What makes this interesting for Rebirth

Chemical Organization Theory studies how reaction networks can settle into self-maintaining organizations. The 2024 review describes how closure and self-maintenance can emerge as resources and reactions interact. It also studies resilience through properties such as redundancy and modular subnetworks.

A notable connection is that a reaction network can be interpreted as a collection of agents or condition-action rules. A reaction catalyst can enable a transformation without being consumed, while larger self-maintaining subnetworks can be treated as higher-order agents with inputs and outputs. This gives us a potential path from primitive local reactions to larger computational modules. See [R77].

### 3.3 What has actually been demonstrated

Research on chemical networks has shown that they can be used for information processing and associative learning. One study evolved simulated chemical networks that could learn associations between event sequences. The authors found small networks capable of the tasks, including a solution with only a small number of core reactions.

However, the networks were found through a non-generational genetic algorithm with an explicit fitness function. Candidate networks were evaluated against fixed input protocols and target outputs, and the weaker network in a comparison was replaced by a mutated copy of the stronger one. This means the result demonstrates that evolved reaction networks can implement associative learning, not that reaction networks spontaneously discover useful learning mechanisms without an outer search or task objective. See [R59].

This is an especially important distinction for Rebirth:
- reaction dynamics can implement memory or computation;
- the network's internal state can change during a lifetime;
- an external process may still be needed to discover or select the reaction structure;
- those are separate mechanisms and should be measured separately.

### 3.4 Strengths

- Reactions give a clean model of local state transformation.
- Components can interact without a central planner selecting every operation.
- Resource creation, consumption, and limits can regulate growth.
- Stable reaction organizations can maintain themselves.
- Modular subnetworks may allow functional specialization and resilience.
- The model can be graph-based, discrete, or continuous depending on the implementation.

### 3.5 Weaknesses

- A well-mixed reaction vessel can lose spatial locality; every component may effectively interact with everything else.
- Continuous concentration dynamics can make memory and computation difficult to inspect.
- Reaction sets may grow combinatorially.
- Stable attractors can be inert or task-useless.
- Self-maintenance does not automatically provide an objective, task competence, or general learning.
- Evolving the reaction network with an external fitness function can move the intelligence into the optimizer rather than the network itself.

### 3.6 Research implications

For a first Rebirth design, a **discrete, graph-constrained reaction system** may be easier to inspect than a continuous chemical simulation. Reactions would only occur among components connected through a local neighborhood or compatible ports.

This is a design hypothesis. We should compare it with spatial cellular systems and shared-medium stigmergy before selecting the substrate.

## 4. Research family B — Cellular automata and morphogenetic computation

### 4.1 Basic model

A cellular automaton consists of cells arranged on a lattice. Each cell has a finite state and updates according to a local rule that depends on its own state and the states of nearby cells.

The global behavior emerges from many local updates. The system does not need an individual cell to know the global state. See [R78].

### 4.2 Relevant demonstrated capabilities

Research on cellular automata studies local rules that produce:
- synchronization across distributed cells;
- density classification;
- stable or self-correcting tilings;
- pattern formation and other collective behaviors.

The 2025 survey by Marcovici treats several of these as inverse problems: given a desired global behavior, find simple local rules that produce it from a disordered starting state. It also examines how randomness changes the dynamics. See [R78].

This is useful for Rebirth because it creates exact tests of whether local interactions can compute something that no single cell is directly told to compute.

### 4.3 Important limitations

A fixed cellular automaton can form impressive patterns without changing its own learning rules. It is a substrate for local computation, not automatically a learning architecture.

Another important warning is that local-rule systems have genuine computational limits. For example, the density-classification problem has no cellular automaton that solves every possible initial configuration perfectly under the standard formulation. A benchmark must therefore state its assumptions and avoid demanding impossible universal behavior. See [R78] and the cellular-automata literature cited therein.

### 4.4 How cells could adapt

Possible mechanisms to investigate:
- each cell has a mutable local rule table;
- cells exchange rule fragments with neighbors;
- local histories affect the future state-transition choices;
- cells create or remove connections or local boundaries;
- groups of cells form persistent higher-level units;
- an outer search process evolves local rules.

These are different hypotheses. If an external genetic algorithm designs all local rules, then the deployed substrate is decentralized but the design process is not. That may still be a useful experiment, but it must be labeled accurately.

### 4.5 Strengths

- Very clear locality and decentralization.
- Small, finite component states make simulation and visualization straightforward.
- Useful distributed-computation benchmark problems already exist.
- Local rules can be inspected and reproduced.
- Can test robustness to missing or perturbed cells.

### 4.6 Weaknesses

- Fixed local rules do not demonstrate learning.
- Grid geometry introduces a strong design bias.
- Information may require many update steps to travel globally.
- Some global tasks are impossible or difficult for specified local rule families.
- Learning local rules can require expensive search and may depend on an external evaluator.

### 4.7 Research implications

Cellular automata should be a major comparison substrate and benchmark source. It is not yet clear that a fixed-grid automaton is the best primary architecture for Rebirth, especially if we want components to form dynamic, non-grid structures.

## 5. Research family C — Stigmergy and shared environmental memory

### 5.1 Basic model

Stigmergy is indirect communication through changes to a shared environment. One component leaves a trace, another detects that trace, and its behavior changes accordingly.

Examples in natural systems include paths or chemical trails. In a computational system, traces could be typed markers, decaying signals, local records, or modifications to a shared graph or workspace.

The key feature is that components influence one another without needing direct communication or a global view.

### 5.2 Why it matters for Rebirth

A shared environment can function as distributed memory:
- components deposit traces of activity;
- other components sense and respond to those traces;
- repeated interactions can reinforce useful pathways;
- fading traces can allow old information to disappear;
- the group can coordinate around information no single component stores.

A 2024 study used Habanero to automatically design stigmergy-based behaviors for robot swarms. In its experiments, the resulting collective behaviors exhibited spatial organization, memory, and communication. It also showed the importance of validating simulation-derived controllers in physical experiments: one alternative performed well in simulation but failed to reproduce its behavior on real robots. See [R79].

### 5.3 A crucial distinction in the Habanero result

Habanero is an offline design method. It searched over combinations of predefined software modules and parameters in simulation before deployment. The resulting robots coordinated through stigmergic traces, but the experiment does not establish that the robots themselves autonomously learned their modules during operation.

This gives us two separate opportunities:
1. use stigmergy as an internal mechanism for decentralized memory and coordination;
2. investigate whether local interactions can adapt or create the structures that use that memory.

The first is supported by prior work. The second remains a Rebirth hypothesis.

### 5.4 Strengths

- Natural way for local components to share information indirectly.
- A shared medium can preserve information after the original component leaves.
- Can support collective memory and coordination.
- Local traces can be designed to reinforce, inhibit, or decay.
- Can work with graph, grid, or spatial substrates.

### 5.5 Weaknesses

- Traces can accumulate, saturate, or become stale.
- A trace's meaning may depend on the task and context.
- Components may follow misleading or outdated traces.
- Local positive feedback can lock the system into a bad attractor.
- A successful collective pattern does not prove that its components learned a reusable computational skill.
- External optimization may be doing most of the design work.

### 5.6 Research implications

A stigmergic layer is a promising candidate for Rebirth's memory mechanism, but it should be tested as a removable component. Compare trace-based memory against direct messages, private local memory, and no persistent memory.

## 6. Research family D — Decentralized digital evolution

### 6.1 Basic model

In ordinary evolutionary computation, a central algorithm typically evaluates candidates, chooses parents, creates variations, and replaces weaker candidates.

Embodied evolution distributes these processes across individuals. In a robot collective, each robot can assess its own performance, exchange inherited program material with nearby robots, and locally participate in selecting and replacing controllers. The process can continue online while the collective performs its task. See [R80].

### 6.2 What this adds

Decentralized evolution could let a Rebirth system:
- retain multiple different component lineages;
- generate variations locally;
- share or exchange useful structures;
- specialize in different local roles;
- adapt while continuing to perform tasks;
- avoid depending on one central parent-selection process.

### 6.3 What it does not solve automatically

Evolution is a search and adaptation process, not a guarantee of intelligence. It needs heritable structures, meaningful variation, differential survival or reproduction, and an environment that gives selection useful consequences.

The outer process also has its own design:
- What can be inherited?
- How are variants created?
- What local evidence affects reproduction?
- How is harmful variation controlled?
- How are useful innovations preserved?
- How does the system avoid losing diversity?
- How can selection operate without a central evaluator?

A digital organism can evolve to exploit a narrow environment without developing reusable skills. Performance and generalization must be measured separately.

### 6.4 Strengths

- Supports online and population-level adaptation.
- Local reproduction and exchange can preserve decentralized operation.
- Can produce specialization and diversity.
- Allows the system's computational organization to change over time.
- Offers a way to investigate open-ended adaptation.

### 6.5 Weaknesses

- Search can be slow and resource-intensive.
- Selection pressure can favor narrow task exploitation.
- Useful innovations may disappear through local drift or replacement.
- Population collapse and homogenization are possible.
- Evaluation is difficult when individuals experience different conditions.
- Evolutionary adaptation can be mistaken for learning inside each component.

### 6.6 Research implications

Decentralized digital evolution should be investigated as a possible later adaptation layer, not assumed to be the initial core. First show that local interactions can perform useful computation. Then test whether decentralized variation and selection improve adaptation and generalization.

## 7. The central research problem: how does local feedback produce useful change?

This is the hardest unresolved part of the Self-Organizing AI.

A task may be solved by a large chain of local interactions. If the final answer is wrong or right, how do the components involved know what to change?

A global task score can tell an external optimizer whether the whole system succeeded. But if that score is broadcast to every component and all components update from it, the system may lose the local credit-assignment property that makes the architecture interesting.

Candidate feedback mechanisms to compare:

### A. Environmental resource consequences

Successful interactions may create or preserve a resource needed for future activity. Components receive local consequences through the normal dynamics of the environment.

Advantage: feedback is native to the system's dynamics.

Risk: resource survival may reward persistence or reproduction rather than the actual task objective.

### B. Stigmergic traces

Components leave local traces of the interactions that led to a useful event. Other components can later respond to those traces.

Advantage: supports distributed memory and indirect credit assignment.

Risk: the trace may credit irrelevant nearby activity, persist too long, or create runaway reinforcement.

### C. Local outcome propagation

A component that receives a reliable local success or failure signal can pass a limited trace to the components that recently influenced it.

Advantage: can assign credit over a chain without broadcasting a full global score.

Risk: attribution becomes ambiguous when many paths or components contribute.

### D. Decentralized selection

Components that repeatedly participate in useful local activity may be more likely to persist, divide, or exchange their structures.

Advantage: can produce long-term adaptation and specialization.

Risk: reproduction may become a proxy for task performance, and ecological success may not transfer to the intended computation.

### E. No feedback adaptation baseline

Keep components and reactions fixed. This is essential for showing whether any proposed learning mechanism actually adds capability.

**Research requirement:** do not combine all feedback channels in the first experiment. Measure each independently before testing combinations.

## 8. Candidate Self-Organizing architectures

### Candidate 1 — Reaction-Graph Organization (RGO)

A graph of typed components interacts through local reaction rules. Components can hold local state, consume and produce typed signals or resources, and participate in recurring functional subnetworks.

The first version would use fixed rules and bounded resources. Later versions would investigate component creation, deletion, connection changes, and local adaptation.

**Strength:** explicit local computation and self-maintaining network organization.

**Main risk:** reaction dynamics may become complex without producing task-useful learning.

### Candidate 2 — Cellular Morphogenetic Computation (CMC)

A lattice of finite-state cells follows local update rules. Cells may later adapt rules, exchange rule fragments, or establish larger persistent structures.

**Strength:** clean locality and established distributed-computation benchmarks.

**Main risk:** the fixed grid and fixed rule bias may restrict the kinds of organization that can develop.

### Candidate 3 — Stigmergic Adaptive Components (SAC)

Components communicate through a shared medium containing persistent, decaying, or transformed traces. The components' arrangement and activity patterns adapt as they sense and modify this medium.

**Strength:** environmental memory and indirect communication are native to the architecture.

**Main risk:** trace reinforcement may become noisy, saturated, or too dependent on the task design.

### Candidate 4 — Decentralized Evolving Ecosystem (DEE)

A population of executable components or agents can exchange, vary, reproduce, specialize, and disappear using local interactions and local evaluation.

**Strength:** supports long-term decentralized adaptation and diversity.

**Main risk:** high search cost, difficult selection, and the possibility of evolving narrow task exploitation.

### Comparison

| Criterion | RGO | CMC | SAC | DEE |
|---|---|---|---|---|
| Natural local interactions | Strong | Strong | Strong | Strong |
| Explicit spatial layout | Optional | Required by default | Optional | Optional |
| Shared environmental memory | Optional | Possible | Core feature | Possible |
| Structural change | Natural extension | Must be added | Natural extension | Core feature |
| Within-lifetime adaptation | Must be designed | Must be designed | Possible through traces | Possible but not guaranteed |
| Across-generation adaptation | Optional | Optional | Optional | Core feature |
| Inspectability | High with typed reactions | High with finite rules | Medium-high | Depends on representation |
| Main challenge | Useful computation vs. dynamics | Local rule adaptation | Credit and trace quality | Selection and search cost |

These are candidate families, not measured rankings.

## 9. Proposed lead direction: local-interaction reaction graph

The strongest next design hypothesis is to investigate RGO as the base substrate and test stigmergic traces as a separate optional memory layer.

A first candidate component could have:
- a type and a small local state;
- a finite set of permitted reaction patterns;
- input and output ports;
- bounded resources or operation costs;
- a limited local neighborhood;
- optional local traces of recent interactions.

A local reaction can:
- consume or preserve input tokens;
- produce a new token or signal;
- modify a component's local state;
- create or remove a connection, if that capability is enabled in the experiment;
- leave a trace in the shared environment.

The system should not start with arbitrary code execution, unlimited component creation, or a central controller that assembles the network.

### Why this is the current lead

- It gives us a precise representation for local computation.
- It can represent both reaction networks and graph-connected components.
- It makes resource constraints explicit.
- It can support self-maintaining structures.
- Stigmergic memory can be added or removed for controlled comparisons.
- It is easier to inspect than a continuous chemical or large spatial simulation.

### Why this is not yet selected

- A graph of condition-action rules could become an ordinary rule-based program with a decentralized scheduler.
- The system may not have a meaningful way to learn which reactions should be retained.
- Local credit assignment remains unresolved.
- Spatial and cellular approaches may produce better robustness or self-repair.
- It is not yet demonstrated that the proposed representation can develop reusable computational modules.

## 10. Trainer decision and experiment design

### Decision

**A custom simulator/environment is required for the leading candidate.** The local interactions, resource flows, and changing organization are part of the architecture itself. A generic task trainer cannot fully define those dynamics.

The shared Rebirth experiment harness can still handle run configuration, seeds, logs, metrics, and result comparisons. We should not build a large standalone trainer framework before the architecture is selected.

### Trainer boundary

The simulator should separate:
1. **Internal system:** the components, reaction rules, memory traces, and self-organizing dynamics.
2. **External task world:** provides inputs, changes in environment, available resources, and output opportunities.
3. **Evaluator:** measures task success, robustness, and cost without directly modifying the internal organization.

The evaluator may know the correct answer, but it must not expose hidden structure to the components.

### Initial benchmark family

**Task 1 — Local signal transformation**

Input symbols enter through a boundary. The system must create the correct output through local reactions. This verifies that the substrate can compute at all.

**Task 2 — Distributed information aggregation**

Many components receive partial information. The system must combine it into a global result using only local communication. Cellular-automata synchronization and density-classification problems provide useful comparison tasks, with careful attention to formal limitations.

**Task 3 — Dynamic routing and coordination**

The system must create or maintain a functional path between input and output while the available topology changes.

**Task 4 — Functional repair**

Remove a component or connection from a previously working organization. Measure whether the remaining system can reorganize and restore the required behavior.

**Task 5 — Changing environment**

Change task demand, resource availability, or an interaction condition. Measure whether the system adapts rather than continuing an outdated organization.

**Task 6 — Reuse and transfer**

After developing a successful organization, provide a new task that uses familiar local operations in an unfamiliar arrangement. Test whether the learned organization or its components help.

**Task 7 — Multi-function organization**

Require multiple input/output transformations. Test whether components specialize, share resources, or form reusable suborganizations.

The first trainer version should be deterministic and fully observable at the external task boundary. Noise, partial observability, and stochastic dynamics should be added after the basic local learning mechanism can be diagnosed.

### Information and feedback rules

For the first experiment:
- components receive only local observations;
- components exchange information only through permitted local links or the shared trace medium;
- the evaluator does not send a global reward directly into the components;
- each feedback mechanism is implemented as a separate test condition;
- system-wide scores are logged externally;
- the simulator must not directly construct the organization being evaluated.

A central scheduler may advance simulation time or choose a local interaction event for computational convenience. If the scheduler chooses which rule to apply based on task knowledge or future outcomes, that becomes hidden central control and must be prohibited or explicitly studied as a baseline.

## 11. Training and adaptation stages

Do not enable every mechanism at once.

### Stage 0 — Fixed local computation

Start with a small population, fixed local rules, and no learning. Establish whether the substrate can solve a task through local interaction.

### Stage 1 — Persistent local state

Allow components to retain local state and interaction history. Test whether persistent internal state helps with sequential tasks.

### Stage 2 — Shared traces

Add stigmergic environmental records with explicit creation, sensing, reinforcement, and decay rules. Test whether the traces improve distributed memory and coordination.

### Stage 3 — Local structural adaptation

Allow connections or local interaction rules to change based on local evidence. Keep the allowed operations bounded and inspectable.

### Stage 4 — Component reorganization

Test specialization, grouping, splitting, merging, and dissolution. Introduce only one operation at a time and measure whether it adds a useful capability.

### Stage 5 — Decentralized variation and selection

Only after the previous stages are understood, test reproduction, inherited component structure, local variation, and decentralized selection.

Each stage should be compared with the previous one under the same task and resource budgets. If a stage adds complexity without measurable benefit, remove it.

## 12. Baselines and ablation experiments

### Baselines

- **Centralized hand-designed pipeline:** a conventional system that directly solves the task.
- **Fixed local network:** the same local substrate with no structural adaptation.
- **Random local system:** comparable components and resources but randomized interaction rules.
- **Central offline optimizer:** a fair external optimizer designs local structures using the same evaluation budget.
- **Fixed cellular automaton:** a local-rule baseline on tasks suitable for CA.
- **Fixed reaction network:** a reaction-based baseline with no learning.
- **Stigmergy-only coordinator:** uses shared traces but does not modify its own component structure.
- **Evolution-only baseline:** changes inherited component designs but has no within-lifetime structural adaptation.

### Ablations

Remove one mechanism at a time:
- no persistent local state;
- no shared trace memory;
- no trace decay;
- no local structural adaptation;
- no component creation or deletion;
- no specialization;
- no local feedback;
- no resource constraints;
- no decentralized selection.

### Metrics

| Metric | What it measures |
|---|---|
| Held-out task success | Whether the organization performs unfamiliar tasks |
| Local-to-global computation | Whether local interactions can combine information globally |
| Adaptation after change | Whether performance recovers after the task or environment changes |
| Functional recovery | Whether a damaged system can restore useful behavior |
| Component contribution | Whether individual components or groups have measurable roles |
| Structural persistence | Whether useful organizations survive beyond the episode that created them |
| Reuse | Whether previously formed structures help on different tasks |
| Modularity | Whether independently functioning suborganizations emerge |
| Diversity | Whether multiple useful structures coexist |
| Centralization dependence | How much performance relies on global scheduling or feedback |
| Resource efficiency | Memory, operation count, runtime, and population size |
| Stability | Whether the system avoids runaway growth, deadlock, or collapse |

Open-ended evolution measures such as the MODES toolbox may be used as secondary diagnostics. They must not replace task performance or generalization measures. See [R29].

## 13. Failure criteria

The proposed architecture should be revised or rejected if:
- it forms complex structures but performs no better than a fixed local baseline;
- global success signals are required to make meaningful updates;
- local feedback consistently strengthens irrelevant components;
- trace memory saturates or keeps obsolete information without a workable decay mechanism;
- it cannot recover from simple component loss;
- it forms specialized groups that cannot transfer to new tasks;
- resource growth becomes unbounded;
- the scheduler effectively chooses the useful structure;
- it cannot outperform a central pipeline or offline optimizer under comparable budgets where those baselines are appropriate;
- its apparent learning disappears when evaluated on unseen task configurations.

## 14. What is still open

1. Should the primary substrate be a graph, a spatial grid, or a hybrid?
2. What is the minimal component that can contribute to useful distributed computation?
3. How should connections form and disappear?
4. What local signal should preserve a useful interaction?
5. How can the system assign credit across long interaction chains?
6. How should local memory and shared environmental memory interact?
7. Can specialization happen without a manually assigned role label?
8. Can the system form higher-level modules that act as new components?
9. How can old organizations be preserved without preventing new ones from forming?
10. Can the system learn under limited resources rather than relying on unlimited component growth?
11. How much of the adaptation should happen during an individual's lifetime versus through population evolution?
12. Can useful structures transfer between environments with different topologies?

## 15. Research decision

**Current lead:** investigate a graph-based local-interaction reaction substrate, with stigmergic traces as an optional memory mechanism.

**Trainer decision:** a custom simulator is required for serious evaluation. Begin with a shared, deterministic task world and an external evaluator. Do not build a separate large training framework yet.

**Evolution decision:** decentralized reproduction and selection remain a later candidate mechanism. Keep them separate from within-lifetime local adaptation until experiments show whether they are useful.

**Implementation status:** not approved. The next research work should focus on the local credit-assignment problem, component and reaction representations, and how to compare graph-based, cellular, and stigmergic substrates under equal task and resource budgets.

**The success criterion is not that the system looks alive or grows complicated structures. It is that local interactions produce persistent, inspectable computational organization that improves performance on held-out tasks and adapts when its environment changes.**

## 12. Additional prior art: learning classifier systems and bucket-brigade credit

A major prior-art baseline for local credit assignment is the **learning classifier system**. Classifier systems combine condition-action rules with mechanisms for updating rule strength or usefulness; the bucket-brigade algorithm was developed to pass credit through chains of rules that contribute to a payoff [R114].

This matters because Rebirth's central question—how a component can receive local evidence that its contribution was useful without a central controller distributing the entire reward—has close relatives. The bucket brigade is not automatically the answer: it has its own assumptions about rule chains, payoff flow, credit diffusion, and stability. But it must be included as a serious baseline rather than described as an unaddressed problem.

A focused comparison should include:
- no adaptation (fixed local interaction rules);
- random local adaptation;
- local environmental traces / stigmergic feedback;
- bucket-brigade or another learning-classifier-system credit mechanism;
- a centralized global-reward controller as an upper-bound control.

Measure whether each method produces persistent, reusable organization, not just successful behavior on the episodes that generated the credit. Keep the local-organization claim distinct from the established classifier-system learning mechanism. Rebirth's unresolved question is whether such local learning can also reorganize the computational substrate in a way that generalizes across tasks.
