# 18 — Cross-Architecture Design Challenge

**Status:** Research review complete; all four architectures remain unapproved for implementation.

**Purpose:** Challenge the leading candidate from each deep dive, compare it with simpler alternatives, expose hidden assumptions, and define experiments that can decide whether the added mechanisms are worth keeping. This document supersedes any impression in documents 14–17 that a current leading candidate is already the preferred build design.

## 1. Executive decision

The four research tracks remain worthwhile, but the preferred designs must be treated as provisional. The strongest conclusion from this review is methodological: do not design the most elaborate architecture first and then search for evidence that it works. Start with the smallest mechanism that expresses the capability claim, compare increasingly complex variants under the same budget, and retain added complexity only when it produces a measurable advantage.

| Track | Previous leading hypothesis | Challenge outcome | Current decision |
|---|---|---|---|
| Structural Learning | Active Counterexample-Guided Mechanism Learner (ACML) | Plausible, but active experimentation, mechanism language, and rule invention are separate questions. | Keep ACML as a candidate, not the winner. Compare passive and active synthesis, finite-state learning, ILP, and trace-based reuse. |
| Self-Organizing | Graph-based local-interaction reaction substrate, optionally using stigmergic traces | Local emergence is not itself learning, adaptation, or useful intelligence. The graph substrate may be an arbitrary early commitment. | Keep local-interaction learning as the claim. Compare graph, spatial, and shared-medium substrates against fixed and centralized controls. |
| Architecture Discovery | Typed Component-Graph Architectures (TCGA), bounded evolutionary mutations, quality-diversity archive | Architecture search is bounded by its primitive language and evaluation objective. QD may add cost without improving discovery. | Keep executable architecture discovery as the claim. Compare program, graph, and grammar representations, and compare simple search before adding QD. |
| Association | Hybrid Associative Learner with distributional discovery, typed graph, sense tracking, activation, and separate grammar learner | The hybrid may combine several weak modules before proving that any one is needed. Graphical models are promising but not universally superior. | Start with a strong sparse distributional baseline and add graph, context, and generation modules only when ablations justify them. |

No implementation is approved. The 200,000,000-byte human-authored English corpus remains a planned Association AI asset and has not been assembled.

## 2. Rules for a fair design challenge

### 2.1 Complexity must pay for itself

Every extra mechanism adds code, runtime, tuning choices, failure modes, and opportunities for hidden assumptions. A more complex candidate should advance only when it improves at least one declared capability without an unacceptable loss in another.

A claimed improvement must be compared under matched:
- training examples or corpus;
- allowed operations and information;
- number of environment or oracle queries;
- wall-clock and memory budgets;
- task splits and random seeds;
- implementation and debugging effort where that can be measured reliably.

Do not let one candidate receive a richer DSL, more hints, more retries, or more evaluation attempts than its baselines.

### 2.2 Use three kinds of evidence

Keep these separate in all future notes:

1. **Published evidence:** results demonstrated by external research, within that work's actual experimental setting.
2. **Rebirth hypothesis:** a design explanation that has not yet been tested by us.
3. **Rebirth evidence:** a reproducible result from our own controlled experiment.

A published result on a synthetic benchmark is evidence that a method can work in that setting. It is not evidence that the same method will dominate on natural language, general reasoning, or a different simulator.

### 2.3 Protect the evaluation process

An adaptive search system can gradually learn the quirks of its evaluator. The outer Architecture Discovery search is especially exposed, but repeated tuning can affect every track.

Use separate development, validation, and locked final test material. Rotate development tasks where appropriate. Keep a final test set hidden from candidate construction and tuning. Report the number of times a result was used to make a design decision. Do not quietly promote a repeatedly queried validation set into a final test set. The reusable-holdout research already identified the general statistical problem of repeatedly adapting hypotheses to the same holdout [R86].

### 2.4 Do not confuse four different outcomes

- **Task success:** the system completes a task.
- **Learning:** experience or data changes the system in a way that improves future performance.
- **Generalization:** the improvement transfers to cases not directly used to create or tune the solution.
- **Useful novelty:** a new structure or behavior is both different and beneficial.

A large component count, a high graph degree, a long learned program, a complex pattern, or a fluent sentence does not establish any of these by itself.

---

## 3. Structural Learning AI: challenge the active mechanism learner

### 3.1 What the architecture is trying to prove

Structural Learning should discover reusable mechanisms or procedures from experience, then use them in new tasks or new combinations. It should not merely remember every example or search from scratch each time.

The current ACML idea proposes candidate state-transition mechanisms, tests them, uses counterexamples to revise them, and composes useful rules. Active experimentation may help it distinguish hypotheses that passive observations cannot separate.

### 3.2 Main challenges

**Challenge A — The mechanism language may predetermine the answer.**

A symbolic learner can only express mechanisms that its representation permits. If the DSL already contains the right operations, types, and abstraction boundaries, the trainer may be supplying much of the intended discovery. If the DSL is too weak, the learner cannot express the hidden rule. If it is too expressive, search becomes expensive and can overfit.

This is not a theoretical corner case. Work on counterexample-guided syntax-guided synthesis found a tradeoff between grammar expressiveness, search performance, and overfitting; a larger implementation grammar can make synthesis harder and permit overly specific solutions [R107]. ILP research likewise identifies language bias and the difficulty of choosing suitable metarules or mode declarations as practical constraints [R05].

**Challenge B — Active experiments may not be worth their cost.**

An active learner chooses observations or interventions. That is valuable when it can select an experiment that distinguishes competing hypotheses. But if passive examples already identify the rule, active selection is extra machinery. If the trainer allows arbitrary queries with no realistic cost, active learning may look artificially powerful.

**Challenge C — A counterexample does not explain the right abstraction.**

A counterexample tells the learner that a candidate is inadequate. It does not uniquely identify whether the candidate needs a new condition, a different state variable, a different operation, or a separate mechanism. Multiple rules can fit the same examples. A learner can react by adding exceptions indefinitely instead of finding a compact reusable concept.

**Challenge D — Causal language needs interventions.**

If the system claims to learn mechanisms rather than correlations, the trainer must permit controlled changes to inputs or environmental conditions. Observing two events together is not enough to establish that one caused the other. The experiment must distinguish a genuine state-transition rule from a coincidental regularity.

### 3.3 Alternatives that must compete

| Candidate | What it tests | Why it may be better |
|---|---|---|
| Passive example-based synthesis | Learn from a fixed set of input-output examples | Establishes whether active experimentation adds value at all |
| Passive CEGIS / counterexample revision | Revise candidates when validation finds a counterexample | Tests whether counterexample feedback is enough without active query selection |
| Active CEGIS / ACML | Choose experiments that distinguish candidate mechanisms | May reduce oracle queries or improve learning under limited data |
| ILP / relational rule learning | Learn relations and reusable logical rules | Offers mature hypothesis languages and search strategies |
| Finite-state or active automata learning | Learn compact state machines from queries and counterexamples | A simpler, strong specialist baseline for sequential hidden-rule tasks |
| Trace-to-library reuse | Mine recurring executable fragments from successful traces | Tests whether reusable structure can be discovered without a full mechanism-invention loop |
| Memorization and search-only controls | Store cases or solve each case independently | Exposes whether the proposed reusable abstractions actually help |

No one baseline is expected to solve every task. The point is to establish what capability each extra mechanism contributes.

### 3.4 Required discriminating experiment

Create several deterministic hidden-mechanism task families:
- simple transformations;
- conditional state transitions;
- relational conditions;
- stateful sequences;
- exception and context handling;
- composition of previously unseen mechanisms;
- rule changes after the system has learned an earlier version.

For each task, give all learners the same visible examples and the same maximum query budget. Keep the generator's implementation and hidden rule inaccessible to the learner. Use held-out primitive combinations and deeper compositions, not only random examples drawn from the same shallow distribution.

Compare:
1. passive examples only;
2. passive counterexample-guided revision;
3. active experiment selection;
4. ILP or finite-state specialist baselines where the task fits;
5. trace-based reuse;
6. lookup-table memorization and fresh search.

Measure held-out accuracy, number and cost of experiments, compactness of the learned mechanism, compositional transfer, recovery after a rule change, and ability to explain which evidence supports a rule.

**Pass condition for active ACML:** it must produce a material, repeatable advantage over passive synthesis on tasks where information-gathering choices genuinely matter. If it only wins because it receives more queries or because the task generator mirrors its DSL, it does not pass.

### 3.5 Trainer decision

A custom deterministic mechanism environment remains likely to be useful, but the trainer itself should be deliberately small. It needs hidden rule generators, controlled intervention points, an oracle interface, held-out task compositions, reproducible seeds, and a strict query budget. The trainer must not hand the learner the hidden rule or use the learner's own representation to generate only easy cases.

**Current status:** ACML remains a candidate. The next research task is not implementation; it is specifying competing mechanism languages and experiment-selection methods, then designing the fair comparison above.

---

## 4. Self-Organizing AI: challenge whether emergence produces learning

### 4.1 What the architecture is trying to prove

Self-Organizing AI should develop useful internal organization through local interactions. Its key distinction is not simply that it contains many distributed components. Local interactions must create or modify global functional organization in a way that helps the system adapt.

Recent review work emphasizes that self-organization needs to be operationalized in context: local interactions may create a global function, but describing a system as self-organizing is not automatically useful for every question [R108]. This is an important warning against using the word "emergent" as a substitute for a measurable capability.

### 4.2 Main challenges

**Challenge A — Emergent patterns are not necessarily useful.**

A reaction network, cellular system, or swarm may produce stable patterns, oscillations, clusters, or complex behavior without learning a useful task. Pattern formation alone is not evidence of adaptation. The system must improve or reorganize in response to relevant experience and show a measurable consequence.

**Challenge B — The scheduler may secretly be the central controller.**

A simulator needs some process to execute interactions. A neutral scheduler is fine. A scheduler that chooses which components should cooperate, routes global task rewards to specific components, or inserts the desired structure is not. We must distinguish execution infrastructure from the controller whose absence the architecture is supposed to demonstrate.

**Challenge C — Local credit assignment may be impossible or noisy for the chosen task.**

A component usually sees only nearby state changes. Its local outcome may not reflect the eventual global benefit. Shared environmental traces can carry information across distance, but they can also be stale, misleading, or exploited. Global reward distributed identically to every component would make training easier but could undermine the claim that learning is local.

**Challenge D — A graph substrate may be an arbitrary early commitment.**

Reaction graphs are one plausible representation. Spatial cells and shared environmental media are also plausible. There is not yet evidence that a graph is the best substrate for the intended behavior. The representation should follow the task's communication and locality requirements, not be selected because it is easiest to visualize.

**Challenge E — Decentralized evolution could hide the real cause of improvement.**

If components reproduce, mutate, and compete, performance may improve through evolutionary selection without any individual component learning during its lifetime. These are distinct mechanisms. The experiment must isolate local adaptation, population evolution, and fixed interaction rules.

### 4.3 Alternatives that must compete

| Candidate | What it tests | Important control |
|---|---|---|
| Fixed local-interaction system | Can useful behavior arise without learning? | Same substrate, no adaptive updates |
| Random local-interaction system | Is apparent organization better than chance interactions? | Same interaction budget |
| Adaptive reaction graph | Can local reaction rules or component states adapt? | No global task reward delivered to components |
| Cellular or spatial substrate | Does neighborhood-based organization work better for spatial tasks? | Same local information and resource budget |
| Stigmergic substrate | Can shared environmental traces support distributed memory and coordination? | Compare with no-trace and trace-reset controls |
| Centralized engineered controller | What is the strongest practical non-emergent baseline? | Equal task information and resource budget |
| Evolving population | Does reproduction and selection add capability beyond lifetime learning? | Compare with no-reproduction and no-within-lifetime-learning variants |

The centralized baseline is not a candidate Rebirth implementation. It establishes whether the extra decentralization has a real advantage in robustness, adaptability, resource use, or another declared property.

### 4.4 Required discriminating experiment

Build several small tasks where local information is genuinely relevant:
- distributing limited resources;
- coordinating work across separated components;
- repairing a disrupted connection or function;
- adapting to a changed environment;
- retaining useful local organization after a perturbation.

Run ablations that remove one mechanism at a time: local adaptation, environmental traces, interaction rules, component creation/deletion, and reproduction. Keep the evaluator's global task score outside the components' observation channels unless that signal is explicitly the mechanism being tested.

Measure task success, resource use, communication distance, recovery time after disruption, stability, robustness to update order, adaptation speed, and useful structural change. Also measure structural complexity so that useless growth is visible rather than rewarded.

**Pass condition for local self-organization:** local adaptation must produce useful behavior that fixed and random local systems do not, and it must offer an identifiable advantage over the centralized baseline on at least one target property. If a centralized or fixed system performs as well at lower cost on every declared target, the self-organizing design has not justified its complexity.

### 4.5 Trainer decision

A custom simulator is still likely required because the learning claim depends on controlled local interactions and measurable environmental consequences. However, the simulator should initially support multiple substrate representations rather than hard-code the reaction graph as the only possible world. A shared experiment harness can handle run configuration and measurement; it cannot replace the distinct simulator.

**Current status:** the local-interaction research direction remains. The graph substrate and optional stigmergic memory are not selected. The next research task is to specify the smallest local component interface and compare graph, spatial, and shared-medium designs with explicit non-learning controls.

---

## 5. Architecture Discovery AI: challenge the outer search process

### 5.1 What the architecture is trying to prove

Architecture Discovery should discover useful computational blueprints, including candidate state, memory, control, and learning procedures. It is different from Structural Learning: Structural Learning acquires reusable mechanisms within a fixed computational framework; Architecture Discovery changes the framework or the organization of the system itself.

Every candidate must have two clearly separated levels:
- **Outer discovery process:** proposes, evaluates, and retains candidate architectures.
- **Inner candidate system:** receives experience and uses its own specified learning process to improve.

A candidate that only performs well because it contains a hand-coded solution to the training tasks has not demonstrated a useful learning architecture.

### 5.2 Main challenges

**Challenge A — The search space is defined by human choices.**

An executable program, typed component graph, or architecture grammar is a language of possible candidates. The allowed primitives, state types, memory operations, control flow, and mutation operators determine what can be discovered. The system cannot discover an architecture that its candidate language cannot express.

This does not make the research invalid, but it changes the claim: the system discovers architectures within a defined search language. It does not discover computation without assumptions or primitives.

**Challenge B — Search performance can be confused with agent learning.**

If a candidate is evaluated on tasks it has already seen, the outer system can evolve special cases. Evaluation must measure how well each candidate learns new tasks, not only whether its initial program solves the task. It should also distinguish the candidate's training time from the outer system's search time.

**Challenge C — The scoring function can define what counts as a good architecture.**

A single weighted score may reward speed at the expense of generalization, or novelty at the expense of usefulness. If resource use, interpretability, robustness, or adaptation are not measured, the search has no reason to preserve them.

**Challenge D — Quality-diversity descriptors can become another form of hand-design.**

MAP-Elites and related quality-diversity methods preserve strong candidates across a chosen behavior space. A 2024 theoretical analysis proves benefits on particular optimization problem classes and explains how behavioral diversity can provide useful stepping stones; this is evidence for QD as a potentially useful search method, not proof that it should be the default for architecture discovery [R110]. The chosen descriptors still determine which forms of difference the archive notices.

**Challenge E — The outer search can overfit its own task generator.**

Repeatedly evaluating candidates on a small task suite lets the search exploit quirks in that suite. Increasing the number of candidate evaluations increases this risk. A sealed final suite and evaluation rotations are therefore central design requirements, not optional polish.

**Challenge F — Search cost can dominate candidate quality.**

A graph architecture with many components and edges may take longer to encode, mutate, validate, and run than a compact program. Candidate runtime, interpreter overhead, rejected programs, and nested training runs all count toward the real compute budget.

### 5.3 Alternatives that must compete

| Candidate | What it tests | Why it belongs |
|---|---|---|
| Bounded enumeration | Enumerate small valid candidates systematically | Strong transparent baseline on tiny search spaces |
| Beam or constraint-guided search | Expand candidates while pruning those that cannot meet constraints | Tests directed search before stochastic evolution |
| Executable Agent Programs (EAP) | Represent the whole candidate as a typed executable program | More direct and potentially simpler than a component graph |
| Typed Component-Graph Architecture (TCGA) | Represent a candidate as stateful components and typed interactions | May make modular organization and local procedures easier to vary |
| Generative Architecture Grammar (GAG) | Generate or transform architectures through explicit grammar rules | Makes allowed structural transformations visible |
| Evolutionary search | Mutate, recombine, and select candidate programs or graphs | Useful when direct enumeration becomes too large |
| Quality-diversity search | Retain high-performing candidates across multiple behavioral descriptors | Justified only if diverse candidates provide measurable stepping stones or robustness |

Do not combine all these methods immediately. First compare candidate representations with simple enumeration or mutation under a small common operation set. Then compare search strategies using the best-performing representations.

### 5.4 Required candidate language

Before a serious search experiment, define:
- allowed state types and data structures;
- allowed primitive operations;
- component or program invocation semantics;
- permitted memory read/write operations;
- permitted internal learning updates;
- control-flow and scheduling rules;
- candidate construction and mutation operations;
- validation rules and rejection reasons;
- operation, memory, and time limits.

The first candidate language should be small enough to understand and inspect. Expand it only after experiments show which missing primitives block useful candidates. Keep the first three Rebirth AIs' core non-neural: no conventional artificial-neuron layers with learned connection weights, backpropagation, or neural search controller. Neural systems remain external baselines only.

### 5.5 Required discriminating experiment

Use small task families that require distinct computational behaviors:
- finite-state sequence tasks;
- transformations with reusable subroutines;
- relational tasks;
- stateful navigation or planning tasks;
- learning after a rule or environment changes;
- tasks where memory, control, or modularity changes the outcome.

Every candidate should be trained using the same experience budget and then evaluated on held-out tasks and held-out combinations. Run two evaluations:
1. **Cold-start evaluation:** how well does the candidate perform before learning?
2. **Learning evaluation:** how much does it improve after a fixed amount of experience?

Measure final performance, learning-curve area, sample efficiency, transfer, robustness to task changes, memory, operation count, runtime, candidate size, and search cost.

Compare bounded enumeration, beam/constraint-guided search, simple evolutionary search, and QD only after the representation is stable enough to make the comparison meaningful. Test more than one descriptor scheme if QD is used. Report whether QD improves the best candidate, the diversity of useful candidates, or both.

Maintain independent training, development, validation, and locked final task suites. Do not let the outer search directly query the final suite. Candidate execution should use a restricted runtime with no unrestricted filesystem, network, or process access.

**Pass condition for architecture discovery:** discovered candidates must outperform reasonable hand-designed and simpler-search baselines on held-out learning tasks under equal budgets. If they only rediscover hand-coded task solutions, or if outer search costs more than the gains it produces, the architecture discovery claim has not passed.

### 5.6 Trainer decision

A custom architecture evaluation trainer is required because the system needs to generate tasks, execute many candidate systems safely, measure their inner learning, and account for the outer search budget. The trainer should support multiple candidate representations and preserve ancestry, configuration, evaluation history, and resource usage. It should not assume QD is the final search method.

**Current status:** executable architecture discovery remains the research goal. TCGA and QD are no longer the default design. The next research task is to define a minimal candidate language and evaluate program, graph, and grammar representations with simple search before adding more elaborate search machinery.

---

## 6. Association AI: challenge the hybrid before accepting it

### 6.1 What the architecture is trying to prove

Association AI should discover, organize, and use relationships among words, phrases, concepts, events, and language structures. It is the only one of the four whose core is open to neural and non-neural approaches; the comparison must remain fair rather than favor a preferred implementation style.

The earlier hybrid combines several components: sparse distributional statistics, explicit typed associations, context and sense tracking, spreading activation, and a separate sequence or grammar learner. That is a reasonable research hypothesis, but it is also a large set of assumptions.

### 6.2 Main challenges

**Challenge A — The hybrid may be five systems before it has one proven advantage.**

A sparse co-occurrence model may already provide strong association retrieval. A typed graph may add interpretability and explicit relation types, but it may also add expensive or noisy structure. Sense tracking may help with ambiguity, but current word-sense induction remains difficult. A language generator may make output fluent without ensuring that the associations it expresses are supported.

The right question is not whether each component sounds useful. It is whether each one adds a measurable benefit when attached to a simpler baseline.

**Challenge B — Co-occurrence is evidence, not a semantic label.**

Words appearing near each other can be related because they are similar, opposites, parts of one topic, syntactically connected, or simply common. A raw edge between them does not identify which relationship holds. Association AI needs to distinguish relation type, context, evidence, and confidence.

**Challenge C — Polysemy can corrupt the whole memory.**

A single word node can merge distinct meanings. Splitting every word into many senses creates a different problem: sparse evidence and unstable clusters. The system must be allowed to preserve uncertainty and revise a sense distinction. Prior research already warns that unsupervised word-sense induction is difficult; it should not be treated as a solved preprocessing step [R95].

**Challenge D — Multi-hop graph paths can manufacture plausible nonsense.**

If A is connected to B and B is connected to C, that does not guarantee A is meaningfully related to C. Broad high-degree nodes can become accidental bridges. Spreading activation can help retrieve indirect relationships, but unrestricted propagation risks turning topical coincidence into apparent knowledge.

**Challenge E — Language generation is not the same as association discovery.**

An n-gram or variable-order sequence model is a useful low-cost baseline for local sequence prediction, but fixed context windows and sparse observations limit its ability to represent long-distance structure [R112]. A grammar learner may add structure but can overfit its grammar assumptions. Neither one automatically solves meaning or evidence support.

**Challenge F — The graphical-model evidence is encouraging but narrow.**

Mao, Huebner, and Willits (2024) reported that a distributional graphical model using spreading activation outperformed the compared spatial and graphical models on a task involving controlled verb-noun selectional preferences in an artificial-world corpus. The work is a meaningful reason to test graph-based distributional representations. It is not a demonstration that a graph hybrid will outperform simpler systems on broad natural-language understanding [R109].

**Challenge G — 200 MB does not guarantee sufficient language coverage.**

The corpus target is a sourcing and experimental constraint, not a scientific guarantee of language competence. Its usefulness depends on author, genre, period, variety, text quality, and rights diversity. It is a foundation for controlled research, not proof that all linguistic knowledge will be learnable from that quantity of text.

### 6.3 Alternatives that must compete

| Candidate | What it tests | Role |
|---|---|---|
| Raw co-occurrence counts | Whether basic frequency context already captures target associations | Minimal baseline |
| PPMI or related sparse distributional memory | Whether normalized word-context statistics improve retrieval | Main transparent non-neural baseline |
| Predictive vector model | Whether a learned distributional representation improves semantic similarity or prediction | Neural comparison baseline where applicable |
| Typed relation store | Whether explicit relationship labels and evidence improve tasks beyond untyped similarity | Add only for tasks that need relation distinctions |
| Context-sensitive word representation | Whether separate contexts or senses reduce ambiguity errors | Add only if held-out word-in-context results justify it |
| Graph retrieval / bounded spreading activation | Whether indirect paths improve relevant retrieval | Compare direct neighbors and constrained paths |
| N-gram / variable-order sequence model | Whether sequence prediction can be handled independently and cheaply | Language baseline |
| Grammar induction or structured sequence learner | Whether compositional phrase and sentence patterns improve generalization | Evaluate separately from association memory |
| Full hybrid | Whether combining the useful modules yields an advantage worth its cost | Final candidate, not the starting assumption |

### 6.4 Required discriminating experiment

Use a small rights-cleared pilot corpus before assembling the full 200 MB. Split by complete work and, where practical, by author. Keep benchmark resources separate from training text and record all source, license, and transformation information.

Test each component in stages:
1. Train a simple count-based and PPMI association baseline.
2. Evaluate direct association retrieval and context-sensitive meaning.
3. Add explicit typed relations with document and sentence evidence.
4. Add context/sense handling and test whether it reduces ambiguity errors.
5. Add bounded spreading activation and test whether indirect retrieval improves over direct neighbors.
6. Evaluate sequence prediction and sentence construction separately.
7. Combine only components that provide additive gains on held-out evaluation.

For graph retrieval, compare direct neighbors, unrestricted activation, relation-constrained activation, and evidence-aware bounded paths. Inspect incorrect high-ranked paths manually. A candidate association should retain supporting source contexts; the system must distinguish a corpus-supported association from a causal or factual conclusion.

Evaluate:
- human free-association similarity where licensing permits;
- word-in-context distinctions;
- typed relation discovery;
- multi-hop retrieval relevance;
- held-out sequence prediction;
- sentence grammaticality and coherence;
- evidence support for generated statements;
- transfer across authors, works, periods, and genres;
- memory, runtime, and corpus ingestion cost.

For the neural comparison, use the same training split and document access. Report model size, compute, preprocessing, tuning, and data exposure. Do not compare a carefully tuned hybrid against an undertrained neural baseline or vice versa.

**Pass condition for the hybrid:** each added module must improve its target capability on held-out material, and the combined system must justify its added storage and runtime. If PPMI is best for association retrieval, use it. If a graph adds evidence and relation control but not generation quality, keep those roles separate. If a neural sequence model is strongest at prediction, report it honestly rather than forcing a graph to do every job.

### 6.5 Trainer and corpus decision

A corpus ingestion and experiment pipeline remains required. A separate dynamic simulator is not essential for the main learning process, but a small synthetic-language generator should be considered a required diagnostic for controlled tests of relation patterns, word order, and compositional structure. It provides known ground truth without replacing natural-language evaluation.

The target remains 200,000,000 bytes of cleaned, uncompressed UTF-8 human-authored English prose. The corpus has not been assembled. Rights review, source diversity, human-authorship evidence, deduplication, work-level splits, and reproducible cleaning remain mandatory.

**Current status:** the sparse distributional baseline becomes the first system to test. The hybrid is a staged assembly of independently evaluated modules, not the default architecture.

---

## 7. Boundaries between the four AIs

The four tracks should remain independent during initial experiments. Their concepts overlap in places, so their claims need explicit boundaries.

| AI | What is allowed to change during its learning? | Primary success claim | What it should not quietly become |
|---|---|---|---|
| Structural Learning | Reusable mechanisms, abstractions, and procedures inside a fixed computational framework | Experience produces reusable knowledge that transfers | An architecture search system that changes its own basic computational framework |
| Self-Organizing | Internal organization produced through local interactions and local adaptation | Local interaction produces useful, adaptive functional structure | A centrally designed network with decorative distributed components |
| Architecture Discovery | The computational blueprint, including memory, processing, control, and learning procedures | Search discovers better learning architectures than the baselines | A task-specific program enumerator mislabeled as general architecture discovery |
| Association | Content associations, contexts, relations, and language structures | Text experience produces useful, evidence-backed relationships and language capabilities | An untyped word graph that treats every co-occurrence as knowledge |

A shared experiment harness is acceptable. It may standardize configuration, random seeds, logs, resource measurement, and report generation. It must not become a shared hidden learning engine. One AI's learned representations should not be imported into another during its baseline evaluation.

After isolated experiments, useful components may be compared for later integration. Integration is a separate research question and should not be used to rescue an architecture that fails independently.

## 8. Common experimental requirements

Every future proof-of-concept should include:

1. **A minimal baseline:** the simplest method that could plausibly solve the task.
2. **A strongest reasonable baseline:** a mature method suited to the task, not a deliberately weak straw man.
3. **An ablation:** remove one central mechanism and measure the effect.
4. **A matched budget:** report examples, queries, time, memory, and operations.
5. **A generalization split:** hold out combinations, tasks, authors, or environments that test the stated capability.
6. **A failure analysis:** record where the candidate loses, not just its average score.
7. **A reproducible run record:** configuration, data version, seed, code revision, and environment.
8. **A decision rule:** state in advance what outcome would keep, change, or reject the design.

A single successful toy example is only evidence that the implementation can do that example. It does not establish general intelligence, open-ended learning, or architecture novelty.

## 9. Revised research priorities

The immediate work should be more focused than four simultaneous implementation projects.

### Priority 1 — Structural Learning
Specify two or three mechanism languages with different expressiveness. Compare active and passive experiment selection before building a larger trainer. The core decision is whether active experimentation adds genuine value and what abstraction language permits generalization without making search intractable.

### Priority 2 — Self-Organizing AI
Define the smallest local component interface and the exact local information available to each component. Compare substrates and adaptation signals before committing to a reaction graph. The core decision is whether locality itself creates an advantage under a measurable task.

### Priority 3 — Architecture Discovery AI
Define a tiny executable architecture language and a fixed candidate evaluation protocol. Compare program, graph, and grammar encodings using simple search first. Add quality-diversity only if the archive's diversity improves the best result, robustness, or the availability of useful alternatives.

### Priority 4 — Association AI
Create a small provenance-audited corpus pilot and establish strong count-based and PPMI baselines. Add typed graph, sense, and spreading-activation mechanisms one at a time. Do not assemble the full 200 MB collection until the ingestion and audit process works on a pilot.

These priorities are research order, not a claim that one AI is more important or more advanced. Each AI still has its own implementation gate.

## 10. Updated readiness verdict

| Requirement | Structural Learning | Self-Organizing | Architecture Discovery | Association |
|---|---|---|---|---|
| Core capability is precisely bounded | Partial | Partial | Partial | Partial |
| Candidate representation selected with evidence | No | No | No | No |
| Learning process specified and tested | No | No | No | No |
| Main alternatives compared fairly | In progress | In progress | In progress | In progress |
| Trainer decision justified | Partial | Partial | Partial | Partial |
| Evaluation and baseline plan defined | Partial | Partial | Partial | Partial |
| Small reproducible experiment completed | No | No | No | No |
| Implementation approved | **No** | **No** | **No** | **No** |

### Final decision

The four research goals survive the challenge, but none of the previous leading architectures has earned a final selection.

- Structural Learning keeps active counterexample-guided mechanism learning as a candidate, with passive synthesis and established symbolic learners as essential competitors.
- Self-Organizing keeps local-interaction adaptation as its central claim, but no substrate has been selected.
- Architecture Discovery keeps executable architecture search as its central claim, but TCGA and QD are not assumed to be the best representation and search method.
- Association keeps evidence-backed relationship learning as its central claim, but the hybrid must be assembled incrementally from tested components.

**No implementation is approved.** The next milestone is to complete the competing design specifications and define the small experiments that can reject weak candidates. Rebirth should build the smallest experiment capable of falsifying an idea, not the largest system that can be imagined.

---

## 11. Sources added for this challenge

See [05-references.md](05-references.md), references R107–R110 and R112. Existing references used throughout this review are cited inline by their R-number.
