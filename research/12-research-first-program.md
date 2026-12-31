# 12 — Rebirth Research-First Program

**Status:** Active research plan. This document sets the order of work before implementation. It is not an implementation specification and does not claim that any proposed architecture is proven.

## 1. Decision: research before building

Rebirth will not begin full implementation of its four AI systems just because an initial concept sounds promising. The research phase continues until each system has a defensible design, a defined learning process, an evaluation plan, and a clear decision about whether it needs a custom trainer or environment.

The goal is not to research forever or to prove every unknown in advance. The goal is to reduce avoidable design mistakes enough that the first full implementation tests a real hypothesis rather than a vague idea. A small, bounded prototype is allowed earlier when it is explicitly an experiment designed to falsify one claim; it must not be presented as a finished AI or as approval to scale.

**Current research tracks:**

1. Structural Learning AI
2. Self-Organizing AI
3. Architecture Discovery AI
4. Association AI

The 200 MB human-authored English text corpus is currently an Association AI requirement. Other systems should receive that corpus only if research gives a clear reason.

## 2. Rules for the research phase

- Keep the four learning systems conceptually and experimentally independent.
- For Structural Learning, Self-Organizing, and Architecture Discovery, retain the current rule that their core computation and learning must not be conventional neural-network layers trained through learned connection weights or backpropagation. External neural baselines may be used for comparison.
- Association AI is not restricted to a neural or non-neural approach. Research must compare alternatives rather than assume the answer.
- Do not assume that every AI needs a separate trainer. Investigate whether each needs a simulator, generated task world, corpus pipeline, evaluator, or only a shared experiment harness.
- Do not call a system intelligent because it has many components, edges, parameters, or high task scores on memorized examples.
- Separate published results, our hypotheses, engineering assumptions, and open questions.
- Record failure cases and evidence against an idea, not just papers that support it.
- Keep source links, experiment configurations, corpus provenance, and decisions traceable.

## 3. Research requirements for every AI

Each research track must produce the following before its implementation is approved.

### A. Architecture specification

Describe:
- the smallest computational units;
- the system's internal representations and memory;
- how information moves and how computation happens;
- what parts can change during learning;
- what is fixed and what can be reorganized;
- how the system receives inputs and produces outputs;
- how the architecture handles ambiguity, errors, contradictory evidence, and limited resources.

Include at least two plausible alternative designs and explain why the selected candidate is stronger or more testable.

### B. Learning specification

Write the complete learning loop in order:
- what experience or data the system receives;
- how it detects something worth learning;
- how it proposes a change;
- how that change is tested;
- how success, failure, and counterexamples affect memory or structure;
- how useful knowledge is retained, revised, or forgotten;
- how the system applies what it learned to unseen cases.

Identify which steps are established techniques and which are Rebirth hypotheses.

### C. Trainer decision

Make an explicit decision for each AI:
- **custom trainer required**;
- **custom environment required, shared trainer harness sufficient**;
- **corpus/data pipeline required, no separate simulator needed**; or
- **existing suitable trainer can be adapted**.

The decision must be justified. If a custom trainer is needed, specify its world, task generator, hidden information, action interface, evaluation oracle, difficulty progression, logging, resource limits, and reproducibility controls.

A trainer is an experimental instrument. It must provide useful experience and reliable evaluation without secretly giving the agent the answers.

### D. Evaluation specification

Define:
- the main capability claim being tested;
- training, validation, and final test separation;
- meaningful baselines;
- ablation experiments that remove one major mechanism at a time;
- sample, time, memory, and compute budgets;
- failure criteria and what result would change the design.

The system must be tested on held-out cases, not just examples it has already encountered.

### E. Implementation readiness

Document:
- minimum viable experiment;
- build order;
- software and hardware needs;
- expected bottlenecks;
- debugging and inspection tools;
- estimated data and storage requirements;
- unresolved questions that can only be answered experimentally.

## 4. Track-specific research questions

### AI 1 — Structural Learning

**Central question:** Can the system turn experiences into reusable mechanisms, abstractions, and procedures that improve performance on new tasks?

Research areas:
- inductive program synthesis and inductive logic programming;
- program abstraction and library learning;
- active automata learning and counterexample-guided revision;
- causal learning and intervention selection;
- compositional generalization and continual learning;
- memory organization, compression, and provenance.

Trainer research:
- determine whether a generated symbolic world is sufficient or whether multiple task environments are needed;
- test a switch/mechanism laboratory, sequence transformations, grid tasks, and state-machine inference;
- ensure the trainer hides its generating rules and evaluates unseen combinations;
- investigate whether active experiments are central to learning or merely an optional efficiency improvement.

Required result:
A concrete representation for learned mechanisms, an explicit method for discovering and revising them, and evidence that reusable structures outperform memorization or search-only baselines.

### AI 2 — Self-Organizing

**Central question:** Can useful computational organization emerge and adapt through local interactions rather than being assembled centrally?

Research areas:
- artificial chemistry and reaction networks;
- cellular automata, membrane systems, and morphogenesis;
- stigmergy and distributed coordination;
- digital evolution and ecological interaction;
- local adaptation, specialization, replication, fusion, and deletion;
- open-endedness, novelty, and functional complexity measurement.

Trainer research:
- determine what sort of world gives local components meaningful work and consequences;
- compare graph-based, spatial, and compartment-based environments;
- define component resources, interaction scheduling, reproduction or restructuring rules, and environmental feedback;
- prevent the evaluator from directly constructing the desired organization;
- distinguish useful organization from complexity that has no task value.

Required result:
A precise component and interaction model, a reproducible environment, and tests demonstrating that locally produced changes create useful capabilities beyond a fixed organization or random interactions.

### AI 3 — Architecture Discovery

**Central question:** Can the system discover useful computational blueprints, including their memory, processing, and learning procedures?

Research areas:
- automated algorithm discovery;
- program synthesis and executable architecture description languages;
- evolutionary computation and quality-diversity search;
- novelty search and open-ended search;
- safe sandboxing, program validation, and resource accounting;
- meta-learning and the distinction between outer-loop search and inner-agent learning.

Trainer research:
- specify an executable language for candidate architectures;
- decide which primitives candidates can use and which designs are prohibited;
- build a sandbox that can run candidate systems under strict time, memory, and action budgets;
- create diverse tasks and held-out evaluation;
- prevent reward hacking, evaluator leakage, and search overfitting;
- investigate how the outer discovery process learns from failed and successful candidate designs.

Required result:
A restricted but expressive architecture language, a reproducible search-and-evaluation loop, and evidence that discovered designs outperform reasonable human-designed baselines under equal budgets.

### AI 4 — Association

**Central question:** Can the system discover, test, organize, and use relationships among words, phrases, concepts, events, and language structures?

Research areas:
- distributional semantics and corpus-based meaning;
- semantic networks, lexical graphs, and graph induction;
- relation extraction and syntactic pattern learning;
- word-sense disambiguation and polysemy;
- multi-hop association and associative memory;
- compositional semantics and grammar acquisition;
- language generation from learned structures;
- neural and non-neural alternatives, compared fairly.

Trainer and data research:
- determine whether the corpus pipeline and benchmark harness are enough, or whether controlled language tasks are also needed;
- design tasks for relation discovery, ambiguity, evidence checking, multi-hop reasoning, phrase structure, and generation;
- keep the source context for each learned association;
- distinguish a useful association from a factual, causal, or logical claim;
- test whether generated language expresses relationships the system actually learned.

Required result:
A concrete association representation, a reliable relationship-discovery and revision process, a language-use mechanism, and tests on held-out texts and tasks.

## 5. The 200 MB human-authored English corpus

The current target is **200 MB of cleaned, uncompressed UTF-8 English text** for Association AI. We will decide and record whether the final target uses decimal MB or MiB before corpus assembly so the size is unambiguous.

### What "human-written" means for this project

The corpus should consist of identifiable works authored by humans, not generated text or text of unknown origin. A source being downloadable or labeled "open" is not sufficient by itself.

Preferred initial source categories:
- historical books and essays with identifiable authors and publication records;
- public-domain manuals, reference works, travel writing, journals, and other nonfiction;
- carefully screened literary works;
- other openly usable human-authored writing with clear provenance and rights.

Project Gutenberg is a promising candidate source because its collection is built from digitized printed works and its policy describes source checks and proofreading. However, its own policy acknowledges legacy items that may not meet its current collection rules. Each work therefore needs individual review rather than automatic inclusion. See [R55]–[R57].

Bulk retrieval must follow the source's official access instructions. The Project Gutenberg robot-access page says automated access to its human-facing website can result in blocking and directs bulk users to its harvest or mirror methods. The source's licensing page also distinguishes works unrestricted under US copyright law from works distributed with permission. Each selected work needs its own rights check.

### Corpus manifest

Every included work must have a record containing:
- stable source identifier and local filename;
- title and author;
- original publication date and edition where known;
- source URL and retrieval date;
- genre or subject category;
- language check result;
- authorship/provenance evidence;
- rights status and applicable license notes;
- original and cleaned byte counts;
- text-quality and duplicate-check results;
- cryptographic file hash.

### Exclusion rules

Exclude:
- AI-generated or suspected synthetic material;
- machine-translated works unless separately approved for a specific experiment;
- anonymous or unverifiable material when human authorship cannot be established;
- copyrighted works without a clear right to use them for the intended research;
- duplicates and near-duplicates;
- corrupted, badly OCRed, or heavily templated text;
- navigation, catalog, boilerplate, and other non-authorial text that would distort the learning task.

### Quality and diversity checks

The corpus should not be 200 MB of nearly identical novels or one author's writing. Track diversity across author, period, genre, subject, and writing style.

Preserve meaningful structure such as paragraph boundaries, punctuation, dialogue, headings, and document boundaries. Remove website boilerplate and digitization artifacts without flattening language structure.

Use exact and near-duplicate detection. Split evaluation data by work and, where practical, by author. A random sentence-level split could leak nearly identical passages from the same book into training and testing.

Keep an untouched source copy and a separate cleaned training copy. The corpus manifest must make every transformation auditable.

### Corpus acceptance gate

Do not declare the corpus complete until:
- the cleaned text reaches the agreed 200 MB target;
- every included work has a manifest entry;
- human authorship and provenance meet the project's defined evidence threshold;
- rights review is complete for the intended use;
- language, quality, and duplicate audits pass;
- train, validation, and test partitions are recorded;
- the dataset can be recreated from the manifest and source files.

## 6. Shared research and experiment infrastructure

The four AIs may use shared infrastructure without sharing a learning engine.

Research whether one common harness can provide:
- task and corpus versioning;
- seeded experiment runs;
- run configuration and source-code version capture;
- standardized input/output adapters;
- wall-clock, peak RAM, disk, and operation-count measurements;
- result tables and reproducible reports;
- held-out evaluation and artifact storage.

Each AI may still require a distinct trainer or environment. The common harness should standardize measurement, not impose one learning method on all four.

## 7. Research workflow and decision gates

### Phase 1 — audit what is already known

Read the current research documents and classify each claim as:
- established by a source;
- supported by an experiment;
- proposed Rebirth design;
- open question;
- outdated or needing verification.

Identify gaps instead of repeating summaries.

### Phase 2 — deep research, one architecture at a time

For each AI:
1. map the closest existing systems;
2. inspect primary papers and implementations where available;
3. compare multiple candidate mechanisms;
4. identify limitations and counterexamples;
5. draft architecture and learning-loop alternatives;
6. decide what trainer and benchmarks would distinguish them.

### Phase 3 — trainer and benchmark research

Compare possible simulation environments, task generators, baseline systems, and evaluation methods. Specify how to keep evaluation independent from the agent's learning logic.

### Phase 4 — corpus sourcing and audit

Build a source shortlist, test the metadata and download process, define acceptance criteria, and measure text quality before assembling the full corpus.

### Phase 5 — design challenge review

For every architecture, attempt to disprove the chosen design:
- Can an existing simpler method do the same job?
- Is the claimed capability just memorization or search?
- Is the trainer accidentally revealing answers?
- Is the reward easy to exploit?
- Does the architecture scale beyond the toy environment?
- Can its learning process be inspected and reproduced?
- What result would make us abandon or change the design?

### Phase 6 — implementation approval

An AI is ready to build only when its research package contains:
1. an architecture specification;
2. a complete learning-loop specification;
3. a trainer decision and, if needed, a trainer specification;
4. benchmarks, baselines, and ablations;
5. implementation stages and resource estimates;
6. a list of unresolved risks and experiments that will resolve them.

The four AIs do not have to pass this gate simultaneously. Each can be approved when its own evidence is strong enough, but Rebirth's research phase continues until there is a defensible plan for all four.

## 8. What happens after research

Only after the design challenge and readiness gate should we begin **full architecture implementation**. This does not prohibit limited research prototypes whose scope, baselines, budgets, and failure criteria are documented in advance.

Build the smallest experiment that can falsify the core hypothesis. Do not start with a large polished AI, a dashboard, or a giant trainer. First prove that the proposed learning mechanism works on a narrow task, then expand its environment and capabilities.

**The research phase is complete when we know what we intend to build, why that design is preferable to its alternatives, how it will learn, how we will train or test it, what data it needs, and what evidence would show that it failed.**


## 9. Research progress update — session 04 complete

Structural Learning's first deep-dive comparison is documented in [14-structural-learning-deep-dive.md](14-structural-learning-deep-dive.md).

Three candidate learning architectures were compared:
- Trace-to-Library Learner;
- Active Counterexample-Guided Mechanism Learner;
- Relational Predicate-Invention Learner.

The active counterexample-guided approach is the current leading hypothesis, with a custom deterministic symbolic environment proposed as its trainer. This is not an implementation approval. The next task is to specify and compare candidate mechanism languages and search methods, then challenge the leading design against trace, ILP, and finite-state baselines.

The next roadmap research tracks remain Self-Organizing AI, Architecture Discovery AI, and Association AI/corpus strategy. Research-first approval gates still apply to every system.


## 10. Research progress update — session 05 complete

Self-Organizing AI's substrate and trainer comparison is documented in [15-self-organizing-deep-dive.md](15-self-organizing-deep-dive.md).

Four candidate families were compared:
- Reaction-Graph Organization;
- Cellular Morphogenetic Computation;
- Stigmergic Adaptive Components;
- Decentralized Evolving Ecosystem.

The current leading direction is a graph-based local-interaction reaction substrate, with stigmergic traces treated as an optional memory mechanism. A custom simulator is likely required. Decentralized reproduction and selection remain a later experimental extension.

The central unresolved question is local credit assignment: how components can adapt based on useful consequences without a global controller distributing task rewards. No implementation is approved. The next planned deep-dive track is Architecture Discovery AI.


## 11. Research progress update — session 06 complete

Architecture Discovery AI's representation, search, and trainer comparison is documented in [16-architecture-discovery-deep-dive.md](16-architecture-discovery-deep-dive.md).

Three candidate representations were compared:
- Executable Agent Programs;
- Typed Component-Graph Architectures;
- Generative Architecture Grammars.

Search methods compared include bounded enumerative/constraint-guided synthesis, evolutionary search, novelty search, and quality-diversity search. The current leading hypothesis is a typed component-graph representation with bounded non-neural evolutionary mutations and a quality-diversity archive.

The trainer decision is a custom architecture evaluation trainer that measures both outer architecture search and each candidate's inner learning process. Search evaluation must be protected against adaptive holdout overfitting. No implementation is approved.

The next planned deep-dive track is Association AI and the human-authored English corpus strategy.


## 12. Research progress update — session 07 complete

Association AI and the human-authored English corpus are documented in [17-association-ai-deep-dive.md](17-association-ai-deep-dive.md).

Four architecture families and a hybrid were compared:
- Sparse Distributional Memory;
- Typed Associative Knowledge Graph;
- Spreading-Activation Associative Memory;
- Predictive Language Association Model;
- Hybrid Associative Learner.

The current leading hypothesis is a hybrid with sparse distributional discovery, an explicit evidence-backed association store, context/sense tracking, bounded associative retrieval, and a separate sequence/grammar learner. Because Association AI is not restricted to a non-neural core, predictive neural models remain valid comparison candidates.

The trainer decision is a corpus ingestion and experiment pipeline. A separate dynamic simulator is not currently necessary, though a small synthetic-language generator may help isolate specific capabilities.

The 200 MB target is defined as 200,000,000 bytes of cleaned, uncompressed UTF-8 English prose. The written OANC subset is a strong contemporary anchor, while Project Gutenberg works can provide historical and literary breadth after individual source and rights review. Association norms and annotated lexical resources remain separate evaluation assets, not part of the raw prose corpus.

The first deep-dive research sessions are now complete for all four AI tracks. No architecture has passed implementation approval. The next phase is to challenge the leading candidates, compare their precise representations and learning procedures, and turn the corpus-source shortlist into a small auditable pilot before any large-scale assembly.


## 13. Research progress update — session 08 complete

The cross-architecture design challenge is documented in [18-cross-architecture-design-challenge.md](18-cross-architecture-design-challenge.md). It challenges the current leading candidates for all four systems and records the simpler alternatives and experiments required before implementation.

The review does not approve any architecture:
- **Structural Learning:** ACML remains a candidate, but active and passive synthesis, ILP, finite-state learning, and trace-based reuse must be compared. Mechanism-language expressiveness and overfitting are central risks.
- **Self-Organizing:** local-interaction adaptation remains the core research claim, but reaction graphs, spatial systems, and stigmergic substrates must be compared. Fixed, random, and centralized controls are required to show that local adaptation is actually useful.
- **Architecture Discovery:** executable architecture search remains the goal, but TCGA and quality-diversity are no longer assumed to be the default. Program, graph, and grammar representations should first be compared using simple search under matched budgets.
- **Association:** the hybrid is no longer the default starting point. Establish count-based and PPMI baselines first; add typed graphs, sense handling, spreading activation, and language-generation modules only when held-out tests show additive value.

The shared design rule is that complexity must earn its place through controlled results. Use held-out tasks, matched information and compute budgets, ablations, explicit failure criteria, and a locked final evaluation set. Keep the four learning engines independent while allowing shared experiment logging and resource measurement.

**Implementation status:** all four AIs remain unapproved. No 200 MB corpus has been assembled. The next work is to finish competing design specifications and the smallest experiments that can falsify weak candidates, rather than beginning full implementations.

## 14. Research progress update — session 09: MECH-0 experimental validation

The outdated RAE/CTE/TPE roadmap has been replaced with a four-track roadmap in [04-experimental-roadmap.md](04-experimental-roadmap.md). A bounded experiment was permitted under the research-first policy without approving the full Structural Learning AI.

The MECH-0 protocol is documented in [19-mech0-experimental-spec.md](19-mech0-experimental-spec.md), with results and limitations in [20-mech0-pilot-results.md](20-mech0-pilot-results.md). The experiment compares lookup, passive random query selection, and active disagreement-based selection over a fixed 48-hypothesis relational mechanism grammar.

The preregistered 100-seed confirmation used three additional queries per learner. Active recovered the exact hidden rule in 100/100 runs and averaged 1.000 locked-test accuracy; passive recovered it in 19/100 runs and averaged 0.595. This supports active query selection within this specific grammar and simulator only. It does not demonstrate open-ended predicate invention, novel architecture, or general intelligence.

The research also adds relational action-model learning as a close Structural Learning baseline, classifier systems/bucket-brigade as prior work on local credit assignment, and NELL as adjacent prior art for persistent language-derived knowledge acquisition. Full implementation approval gates remain unchanged. The 200 MB Association AI corpus has not been assembled.\n\n## 15. Proposed next experiment — MECH-1 cross-domain concept reuse\n\nThe next research design is [21-cross-domain-concept-reuse.md](21-cross-domain-concept-reuse.md). It tests whether a learned intermediate predicate can be reused across electrical, fluid, and access-control task families with distinct primitive relations and output predicates, while avoiding overgeneralization when a new domain has an additional condition. The experiment is not yet preregistered or implemented. It must compare against predicate invention, relational action-model learning, TRAMP-style transfer, and program-library baselines.\n