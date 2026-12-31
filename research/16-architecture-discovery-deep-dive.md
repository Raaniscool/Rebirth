# 16 — Architecture Discovery Deep Dive: Searching for Entire Computational Systems

**Research session:** 06  
**Status:** Historical candidate comparison. Its early typed-graph preference is superseded by document 18, which requires representation and search-method comparisons before selection. No implementation is approved.  
**Question:** Can a non-neural discovery process invent complete agent architectures, including their representations, memory, computation, control, and learning procedures, and identify which designs generalize beyond the tasks used to discover them?

## 1. Executive conclusion

Architecture Discovery AI must search for more than a good program that solves one task. Its target is a complete executable agent design, including the way that candidate learns from experience.

The research identifies three candidate architecture representations:

1. **Executable Agent Programs (EAP):** a complete agent is written as a program with explicit initialization, perception, memory, learning, and action procedures.
2. **Typed Component-Graph Architectures (TCGA):** an agent is a graph of stateful components with typed interfaces, communication links, and local update procedures.
3. **Generative Architecture Grammars (GAG):** a compact set of production rules generates or modifies a component system, potentially allowing the agent's internal organization to change during operation.

It also identifies four relevant search strategies:

- bounded enumerative or constraint-guided synthesis;
- evolutionary program or graph search;
- novelty search;
- quality-diversity search, such as MAP-Elites.

These strategies solve different problems. None should be assumed to be the universal answer.

**Current leading hypothesis:** use typed component graphs as the main candidate representation, with each component's local behavior expressed in a small typed executable language. Search these blueprints using bounded evolutionary mutations while maintaining a quality-diversity archive of structurally different candidates. This is a proposed combination, not a proven best method.

The most important research decision is to evaluate each candidate as a *learning system*, not merely as a fixed solver. It must receive training experiences, change its own internal knowledge or organization according to its included learning procedure, and then perform on held-out tasks.

## 2. Define the discovery target

An architecture candidate should specify enough information to execute as a self-contained agent.

At minimum, its blueprint must describe:

1. **Input and observation:** what the candidate can perceive and how observations are represented.
2. **State:** the information it can keep during an episode.
3. **Memory:** what persists across episodes and how it is organized.
4. **Processing:** the primitive operations and procedures available to it.
5. **Control:** how it schedules or chooses which operations to execute.
6. **Learning:** how experience changes its internal state, procedures, or organization.
7. **Action:** how it chooses and emits an output or environment action.
8. **Resource policy:** how it uses bounded memory, processing steps, and time.

The candidate may contain symbolic rules, search procedures, state machines, graph transformations, queues, records, local interaction systems, or other allowed mechanisms. The first three Rebirth AIs must keep conventional neural layers, learned neural connection weights, backpropagation, and neural search policies out of their core. An external neural system can be a comparison baseline if useful, but not part of the discovered candidate or its search controller.

### 2.1 Architecture versus program

Every executable architecture can be represented as a program at some level. The distinction is the object being searched.

- Structural Learning AI searches for reusable concepts and mechanisms within an already chosen computational framework.
- Architecture Discovery AI changes the framework itself: its components, memory, control flow, communication, update rules, and learning organization.

For example, discovering a reusable rule for sorting a list inside a fixed execution model is Structural Learning. Discovering an agent that uses an event-driven graph of local processes, a persistent episodic store, and a different learning mechanism is Architecture Discovery.

The distinction is about the scope of the design change, not whether the implementation happens to be stored as source code.

## 3. What existing research demonstrates

### 3.1 AutoML-Zero: searching complete learning algorithms

AutoML-Zero searches for machine-learning algorithms using low-level mathematical primitives rather than relying exclusively on expert-designed layers. Its candidate algorithms have explicit procedures for setup, prediction, and learning. Evolutionary search discovered useful algorithms, including two-layer neural networks trained by backpropagation, as well as other algorithmic components. The work demonstrates that complete algorithmic procedures can be searched from simple operations, but it does not supply a non-neural Rebirth architecture. See [R32] and [R81].

The primary paper also emphasizes how sparse a generic search space can be. Its results depend on efficient infrastructure, proxy tasks, mutation, and methods for avoiding repeated evaluation of functionally equivalent programs. The search language reduces human bias but does not remove design choices: researchers still select primitives, memory, program structure, task distribution, and evaluation procedure. See [R81].

**Rebirth lesson:** candidates need explicit executable learning and processing procedures, and the search system must manage sparse spaces carefully. We should exclude the neural mechanisms that AutoML-Zero discovered, while studying its general program-search method.

### 3.2 Search-based program synthesis

Program synthesis research shows that representation and search are inseparable design decisions. A 2017 survey describes enumerative search, constraint solving, stochastic search, and deduction-based synthesis, emphasizing the trade-off between an expressive program space and one that can be searched efficiently. See [R71].

A 2025 review mapped 67 studies of search-based program synthesis and compared search strategies, input forms, and program representations. It found tree representations to be common, with linear sequences and rule-based representations also used. It notes that search cost increases with the size and complexity of the space and the expense of candidate evaluation. See [R82].

A separate 2023 survey of evolutionary program synthesis reports that evolutionary approaches work better on tasks with simple input-output mappings than on complex tasks requiring several subproblems, loops, or recursion. It recommends evaluating useful intermediate progress, not only final outputs. See [R92].

**Rebirth lesson:** one representation will not suit every candidate family. We must measure the cost of candidate generation, validation, and execution, and include tasks that require state, composition, and learning rather than simple input-output mapping.

### 3.3 Quality-diversity and MAP-Elites

Ordinary optimization often keeps the single candidate with the best objective score. Quality-diversity (QD) methods instead preserve multiple high-performing solutions that differ along selected behavioral or structural dimensions.

MAP-Elites divides a feature space into regions and keeps strong solutions in those regions. The idea is to illuminate a family of designs rather than collapse the entire search onto one winning candidate. See [R84] and the 2026 QD survey [R89].

For Architecture Discovery, possible descriptor dimensions include:
- memory model;
- component topology;
- centralized versus local control;
- symbolic versus procedural state representation;
- rule-based versus search-based update;
- degree of modularity;
- internal learning mechanism;
- resource-use profile.

Descriptors must be chosen carefully. If we preserve diversity only in superficial properties such as component count, we may fill an archive with structurally different but functionally identical candidates. If we describe only behavior, fundamentally different internal architectures may be collapsed into the same region.

**Rebirth lesson:** preserve candidates that differ in meaningful computational organization, while still requiring minimum capability and reliability.

### 3.4 Novelty search

Novelty search was proposed as a way to avoid deceptive objectives that can trap search in unproductive regions. Instead of rewarding progress toward a possibly misleading objective, it rewards behavior that is different from what has already been observed. The original paper reported benefits on particular deceptive maze-navigation and biped-walking tasks. It is not a universal replacement for performance objectives. See [R85].

For Rebirth, novelty could help the discoverer escape an early local optimum. But novelty by itself may produce architectures that behave in unusual ways without being useful.

**Rebirth lesson:** novelty can be a search signal or archive dimension, but candidate usefulness, generalization, and resource constraints remain essential.

### 3.5 Multi-objective algorithm discovery

MOAZ extended AutoML-Zero with multiple objectives, trading off predictive accuracy and algorithmic complexity. Its reported evaluation was on linear regression tasks, so the specific numerical improvements should not be generalized to broader architecture discovery. It nevertheless demonstrates the value of preserving trade-offs rather than optimizing one metric. See [R83].

**Rebirth lesson:** do not collapse capability, learning efficiency, memory, computation, and robustness into one arbitrary weighted score before understanding their trade-offs. A Pareto archive can reveal different useful designs.

### 3.6 Recent full-algorithm synthesis: FunSearch and ATLAS

FunSearch pairs a pretrained language model with a systematic evaluator. It stores candidate programs, samples strong candidates, asks the language model for new programs, executes them, and retains candidates that score well. It produced new constructions for a mathematical problem and improved heuristics for bin packing. Its creative searcher is a pretrained LLM, so it is not a compliant core for the first three Rebirth AIs. Its separate evaluator and program database are still useful architectural ideas to study. See [R88].

A 2026 preprint, ATLAS, investigates scaffold-free full-algorithm synthesis and uses embedding-guided quality-diversity search to keep different candidate designs. Its generator is also an LLM. It is therefore a recent comparison point for the problem of full architecture synthesis, not a search controller that Rebirth should adopt under its non-neural rule. See [R90].

**Rebirth lesson:** keep the candidate database, evaluator, validity checks, and search controller as separate, inspectable subsystems. The generator can be evolutionary or symbolic rather than neural.

### 3.7 AlphaDev: correct, efficient low-level algorithms

AlphaDev used deep reinforcement learning and a transformer-based representation to discover fast sorting and other low-level routines. The authors report that some generated routines were integrated into LLVM's C++ standard library. It is an impressive demonstration of searching executable algorithms with strict correctness and performance evaluation, but its learning controller is neural and its target is specialized algorithm optimization rather than complete agent architecture discovery. It is not suitable as the Rebirth core. See [R87].

**Rebirth lesson:** correctness must be checked separately from performance, and performance proxies such as program length should not be mistaken for actual runtime or resource use.

## 4. Candidate representation A — Executable Agent Programs (EAP)

### Core idea

Represent each complete candidate as one structured program with explicit procedures for initialization, perception, state update, memory retrieval, learning, and action selection.

A candidate could have these entry points:
- initialize;
- observe;
- update;
- learn;
- choose_action;
- consolidate_memory.

The exact interface is supplied by Rebirth. The instructions and control flow inside those procedures can vary within the permitted language.

### Search operations

- insert or remove an instruction;
- replace an operation;
- change an argument or data type;
- add or remove a condition;
- create or inline a subprocedure;
- change memory operations;
- change control flow;
- alter the learning procedure.

### Strengths

- Compact, executable, and relatively direct to validate.
- Works with enumerative synthesis, constraint solving, or evolutionary program search.
- Can express very different procedures if the language is sufficiently expressive.
- Makes it possible to run candidates through the same agent interface.
- A natural starting point for tiny algorithm-discovery tasks.

### Weaknesses

- A long program can be difficult to interpret and compare structurally.
- Candidate edits can break many downstream instructions.
- Search can suffer from invalid programs and code bloat.
- It may be difficult to preserve useful modules when changing a complete program.
- If the language has only fixed functions, the candidate may not be able to invent a new component organization.

### Assessment

EAP is the easiest representation to execute and a strong baseline. It may be ideal for a tiny first search, but might constrain the kinds of component organization the user wants Architecture Discovery to investigate.

## 5. Candidate representation B — Typed Component-Graph Architectures (TCGA)

### Core idea

Represent an architecture as a typed graph of stateful computational components.

Each component has:
- an explicit type;
- local state;
- a limited set of permitted operations;
- input and output ports;
- a local update procedure;
- a resource budget.

Edges define how information or events move between components. A separate execution rule determines when a component is activated.

Possible component roles include:
- observation parser;
- event memory;
- symbolic rule store;
- search process;
- experiment selector;
- procedure executor;
- action selector;
- consolidation process.

These are examples of possible modules, not mandatory components. A candidate should be allowed to combine or omit them if its design remains valid.

### Search operations

- add or remove a component;
- split or merge components;
- change component type;
- add, remove, or reroute an edge;
- change port types;
- replace a local update procedure;
- change the execution schedule;
- add or remove a memory structure;
- alter how components create or update other components.

All mutations must preserve a valid architecture interface or pass through a repair/validation step.

### Strengths

- Internal organization is visible and measurable.
- Can support local, event-driven, or hierarchical architectures.
- Makes memory, communication, modularity, and scheduling explicit.
- Naturally preserves useful components during structural edits.
- Supports meaningful quality-diversity descriptors.

### Weaknesses

- Graphs create a large combinatorial search space.
- Many different graphs may implement the same behavior.
- Scheduler design can quietly become the real central intelligence.
- Component interfaces may be too restrictive or too broad.
- Graph validity does not guarantee that the whole architecture learns effectively.

### Assessment

TCGA is the current leading representation because it makes the organization of a complete system explicit. Its biggest risk is search complexity. A small typed component language and strict graph validation will be necessary.

## 6. Candidate representation C — Generative Architecture Grammars (GAG)

### Core idea

Represent an architecture as a set of production rules that generate or modify a computational organization.

A grammar might say:
- a memory system can be constructed from a store, retrieval operation, and update rule;
- a process can contain a controller and subordinate procedures;
- a component group can be expanded into a repeated local structure;
- a learned module can be incorporated into a larger architecture.

The grammar itself is part of the candidate blueprint. Different grammars can create different internal systems, potentially changing their organizations as they operate.

### Strengths

- Supports hierarchical and recursive architectural descriptions.
- Can compactly describe repeated structures.
- Provides a route to architectures that grow or reorganize during operation.
- Can make structural regularities explicit.

### Weaknesses

- The grammar's production rules strongly bias which structures can be produced.
- Grammar search is itself another search problem.
- A candidate may produce the same architecture repeatedly or grow without limit.
- It is hard to know whether a new grammar is a genuinely different architecture or merely another encoding of an existing program.
- Runtime generation adds another layer to validation and execution.

### Assessment

GAG is the most ambitious representation but also the least constrained. It should remain a research alternative until the simpler program and component-graph approaches show clear limits.

## 7. Representation comparison

| Criterion | EAP | TCGA | GAG |
|---|---|---|---|
| Executable form | Structured program | Typed graph plus local procedures | Production rules that generate a system |
| Explicit component organization | Limited or encoded in program structure | Core feature | Generated by the grammar |
| Ease of validation | Relatively high with a DSL | High if types and interfaces are strict | More complex |
| Structural diversity | Program and control-flow variation | Component, topology, memory, and schedule variation | Grammar and generated-structure variation |
| Search-space size | Large | Very large | Potentially unbounded |
| Interpretability | Procedure-level | Component and connection-level | Depends on grammar and expansion |
| Best first role | Simple search baseline | Leading candidate | Later research alternative |

## 8. How the discoverer could search

The architecture representation and search method are separate decisions. Each representation could be paired with different search methods.

### A. Enumerative and constraint-guided synthesis

The system systematically explores candidates within a bounded grammar or representation. Type rules and logical constraints reject invalid candidates early.

Advantages:
- deterministic and reproducible;
- can be exhaustive within a small bounded space;
- useful for proving that no candidate exists within a limited search bound;
- strong for tiny benchmark tasks and component combinations.

Limitations:
- candidate counts grow rapidly with size;
- even small spaces become infeasible;
- exhaustive search only establishes completeness inside the chosen bounds and language.

Best use: build tiny baselines and validate search operators.

### B. Evolutionary program or graph search

Maintain a population of candidates. Apply mutations and recombination, execute candidates, evaluate them, and retain useful ones.

Potential mutations include:
- component addition or deletion;
- edge changes;
- procedure replacement;
- memory-structure changes;
- control-flow changes;
- update-rule changes;
- composition of subgraphs or subprocedures.

Advantages:
- works with discrete, combinatorial representations;
- can make multiple small design changes;
- can retain information from successful candidates;
- can be parallelized across candidate evaluation runs.

Limitations:
- sparse spaces can make useful candidates very rare;
- random mutations often produce invalid or much worse systems;
- selection can converge prematurely;
- recombination can destroy useful interactions;
- search cost rises with candidate execution time.

Best use: main candidate generator after a typed architecture representation and evaluation protocol are stable.

### C. Novelty search

Maintain candidates that exhibit new structural or behavioral properties, rather than always following one performance score.

Advantages:
- can escape misleading objective gradients;
- can preserve unusual computational organizations;
- useful for exploring a deceptive architecture space.

Limitations:
- novelty can produce useless systems;
- behavior descriptors can miss important internal differences;
- novelty alone does not establish general capability.

Best use: encourage exploration or define a diversity measure, not replace task evaluation.

### D. Quality-diversity search

Maintain an archive of candidates that are both useful and different according to defined descriptors. MAP-Elites is a well-known example.

Advantages:
- preserves multiple architectural families;
- avoids collapsing immediately to one winner;
- makes performance trade-offs across structural types visible;
- can preserve designs useful for different task families.

Limitations:
- descriptors are selected by researchers and therefore bias the search;
- the archive can become expensive or mostly empty in high-dimensional spaces;
- a descriptor may distinguish superficial rather than meaningful differences.

Best use: a candidate archive once we know which structural dimensions matter.

### E. Bayesian or surrogate-assisted search

A model estimates which candidate to evaluate next based on previously measured designs. Quality-diversity research has also explored Bayesian optimization for expensive search.

This might reduce the number of full candidate evaluations, but it introduces a learned predictor into the outer loop. For the first three Rebirth AIs, a neural surrogate would violate the non-neural core requirement. A symbolic or statistical surrogate could be investigated separately, but its accuracy and bias would need their own evaluation.

Best use: later research if candidate execution becomes the dominant cost.

## 9. Search-method decision

The current proposal is a staged combination:

1. **Small bounded enumerative tests** validate the architecture language and candidate validator.
2. **Evolutionary graph mutations** explore larger architectures.
3. **Quality-diversity archiving** preserves structurally distinct candidates.
4. **Novelty diagnostics** can identify unexplored regions, but do not replace measured task capability.
5. **Independent held-out evaluation** decides whether a candidate is genuinely better.

This is not a claim that the combination is novel. Its value must be tested against the constituent methods and simpler alternatives.

The initial outer search engine should remain fixed and inspectable. It can be a non-neural evolutionary/QD process. The system may discover new *inner* architectures and learning procedures without first having to redesign its own outer discovery engine.

There is no way to remove every human design choice. Researchers always choose a representation, allowed operations, interface, task distribution, or evaluation criterion. The honest goal is to minimize unnecessary restrictions and measure how sensitive the discoveries are to the search language.

## 10. A critical distinction: discover a learner, not merely a solver

This is one of the most important requirements for Rebirth.

A candidate architecture that solves all training tasks using a fixed rule may be a good solver, but it has not demonstrated that its internal learning system works.

Each candidate must be evaluated in two phases:

### Inner learning phase

The candidate receives new experiences or task examples. Its own architecture-defined learning procedure changes its state, memory, rules, or internal structure.

### Outer evaluation phase

After learning, the candidate is tested on:
- new instances from familiar task families;
- new combinations of familiar rules;
- new tasks from held-out families;
- changed environments;
- earlier tasks revisited after later learning.

The evaluator must measure improvement caused by the candidate's internal learning process. Compare performance before exposure, after exposure, and after a delay or task change.

A candidate whose "learning procedure" is empty, or whose only success is built into its initial program, should be classified separately.

## 11. Candidate blueprint schema

A future candidate architecture description could include the following sections:

### A. System interface
- input format;
- observation format;
- action or output format;
- environment API.

### B. Component inventory
- component identifiers and types;
- allowed local operations;
- state definitions;
- resource limits;
- port types.

### C. Communication and execution
- graph edges or event channels;
- scheduling method;
- data-flow or control-flow rules;
- synchronization conditions.

### D. Memory
- transient state;
- persistent records;
- retrieval operations;
- update, deletion, or consolidation behavior;
- total memory limits.

### E. Learning
- what counts as experience;
- how a candidate change is proposed;
- how it is tested;
- how errors change future behavior;
- how knowledge is retained or forgotten.

### F. Architecture revision
- permitted self-reorganization operations;
- rules for adding, removing, or replacing components;
- validation of revised structures;
- rollback when a revision damages performance.

### G. Resource accounting
- operations per episode;
- memory usage;
- candidate growth;
- runtime limits;
- learning and evaluation budgets.

This schema is a starting proposal. Research must decide which fields are necessary and which are too restrictive.

## 12. Evaluation and trainer decision

### Decision

**Custom architecture evaluation trainer required.**

The trainer is not just a task environment for one candidate. It must execute many different candidate architectures, give each a fair learning experience, record its internal changes, and assess whether those changes improve performance.

The trainer should consist of four distinct pieces:

1. **Task generator:** creates reproducible environments and task sequences.
2. **Candidate runtime:** executes valid architectures in an isolated, resource-bounded environment.
3. **Learning evaluator:** measures how each candidate changes through experience and how well the changes transfer.
4. **Search archive and run manager:** tracks candidate blueprints, ancestry, mutations, evaluation history, and resource use.

The architecture search algorithm is the discoverer's own outer process. The task generator and evaluator are the trainer. Keep these roles separate.

### Initial benchmark families

**Family A — Sequence transformations:** candidates must learn reusable transformations and compose them on unseen sequences.

**Family B — Grid navigation:** candidates must learn transition rules or strategies and transfer across new layouts.

**Family C — Hidden state machines:** candidates must infer finite-state behavior from observations and queries.

**Family D — Relational mechanism tasks:** candidates must generalize mechanisms across different object identities and relations.

**Family E — Continual task streams:** candidates must retain useful old knowledge while learning new tasks.

**Family F — Changing environments:** candidates must detect when a previously valid rule or strategy no longer works and adapt.

Do not give every candidate the same task instances during every run and then treat random seeds as independent task families. Include held-out task generators and compositions that the search process never sees.

### Candidate execution limits

Every candidate must:
- pass syntax and structural validation;
- satisfy type and interface constraints;
- run under a fixed operation budget;
- have bounded memory;
- have a wall-clock timeout;
- execute without unrestricted filesystem, network, or operating-system access;
- produce replayable logs and a versioned architecture description.

Invalid or non-terminating candidates are rejected before or during execution. Correctness and task performance are measured separately.

### Search and evaluation splits

Use at least four levels:

1. **Search tasks:** used repeatedly to guide the outer search.
2. **Selection tasks:** used to compare and retain candidates, with a controlled budget.
3. **Locked validation tasks:** queried rarely and not used for routine mutation decisions.
4. **Final test tasks:** inaccessible to the search process until candidates are frozen.

Because the searcher adaptively tries many architectures, repeated testing can overfit a validation set even when the candidate generator itself is not trained on that set. Research on adaptive data analysis and reusable holdouts explains why repeated reuse of evaluation data can undermine the reliability of a final result. See [R86].

Prefer holding out entire task families, mechanisms, and environment structures, not only random seeds. The test suite should be created or refreshed after a major candidate family is frozen.

## 13. Baselines and ablations

### Baselines

- human-designed symbolic agent architectures;
- fixed architecture with only its parameters or rules adjustable;
- random valid architecture generation;
- bounded exhaustive search on a tiny candidate space;
- evolutionary search without a diversity archive;
- quality-diversity search with the same evaluation budget;
- novelty-only search;
- program representation versus component-graph representation;
- candidate architecture with learning disabled;
- external neural reference, if useful for context, without placing neural components inside the Rebirth discoverer.

### Ablations

Remove one part at a time:
- no inner learning procedure;
- no persistent memory;
- no architecture mutation;
- no component graph edits;
- no quality-diversity archive;
- no novelty pressure;
- no multi-task evaluation;
- no held-out-family evaluation;
- no resource penalty or limits;
- no adaptive experiment or curriculum mechanism.

### Measurements

| Metric | What it tests |
|---|---|
| Valid candidate rate | How often search creates executable architectures |
| Candidate discovery cost | Resources required to find useful designs |
| Learning gain | Improvement from experience within each candidate |
| Held-out task performance | Whether candidate capability transfers |
| Compositional generalization | Whether known mechanisms combine in new ways |
| Continual retention | Whether new learning damages old tasks |
| Adaptation after change | Whether candidate learning responds to changed conditions |
| Structural diversity | Whether genuinely different architectures are preserved |
| Resource use | Memory, runtime, operations, and storage |
| Reliability | Whether results reproduce across seeds and task samples |
| Search efficiency | Useful discoveries per evaluation budget |
| Language sensitivity | Whether results depend heavily on the allowed primitive vocabulary |
| Interpretability | Whether a discovered blueprint can be inspected and replayed |

Do not turn all metrics into a single score immediately. Use hard minimum requirements for validity and task success, then preserve trade-offs across learning quality, generalization, resource use, and architecture diversity.

## 14. Failure criteria

The current lead should be revised if:
- discovered architectures do not learn better than fixed baseline agents;
- the search finds only minor variations of one human-designed template;
- candidate quality collapses on held-out task families;
- the search repeatedly exploits quirks of the task generator;
- the architecture language cannot express useful alternatives;
- the candidate validator or scheduler determines most of the candidate's behavior;
- the search archive preserves superficial rather than meaningful diversity;
- candidate evaluation costs grow so quickly that the system cannot explore a useful number of designs;
- internal learning does not improve held-out performance;
- results are too sensitive to random seeds or primitive choices to reproduce.

## 15. Research implications of the newest work

The 2025 search-based synthesis review emphasizes the importance of the representation and the rising computational cost of search and evaluation. The 2026 quality-diversity survey provides an updated map of archive, selection, mutation, and evaluation choices. FunSearch and the 2026 ATLAS preprint demonstrate promising full-program search pipelines, but both rely on LLM-generated proposals and therefore serve as external comparisons rather than core design templates for Rebirth's non-neural Architecture Discovery AI. See [R82], [R89], [R88], and [R90].

The important opportunity is not simply to make another program generator. It is to build an outer discovery process that can compare complete candidate learners under controlled experience and preserve different computational designs for further study.

## 16. Research decision

**Current leading candidate representation:** Typed Component-Graph Architectures (TCGA), with each component containing a small typed executable procedure.

**Current leading search method:** bounded evolutionary graph/program mutations combined with quality-diversity archiving. Enumerative and constraint-based synthesis should be used on tiny subspaces to validate the representation and provide baselines. Novelty search is an optional exploration signal, not a replacement for performance.

**Trainer decision:** a custom architecture evaluation trainer is required. It must execute candidate agents, expose each to learning episodes, assess internal learning gains, and test on locked task families.

**Outer-loop decision:** keep the first discovery engine fixed and non-neural. Searching for inner architectures is already a substantial problem. Meta-discovering the outer search engine can be researched later, after the first searcher has a reproducible baseline.

**Implementation status:** not approved. The next research task is to compare candidate graph schemas and typed architecture languages, define minimum capabilities for a candidate learner, and investigate search-space growth and evaluation leakage before writing an architecture search engine.

**Success means discovering multiple structurally different, reproducible architectures whose own learning mechanisms improve their performance on unseen task families under matched resource budgets. It does not mean merely evolving a large program or finding one high-scoring solution to a familiar benchmark.**
