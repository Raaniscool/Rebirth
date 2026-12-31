# 13 — Research Audit: What We Know, What Is Missing, and What Must Be Decided

**Research session:** 03  
**Status:** Evidence audit and revised research priorities. This is not approval to implement any AI.  
**Scope:** Structural Learning, Self-Organizing, Architecture Discovery, Association AI, and the 200 MB human-authored English corpus.

## 1. Overall verdict

The current research is a good concept map, but none of the four AIs is implementation-ready.

The existing documents identify relevant research areas and promising directions. They do not yet specify enough detail to build a strong system without making major guesses about its internal representation, learning loop, trainer, or evaluation.

The biggest change from this audit is that we should stop treating the four initial ideas as if they already have settled architectures. They are four research hypotheses. We need to compare competing designs before selecting one.

### Readiness snapshot

| Track | What is reasonably grounded | Largest unresolved issue | Readiness |
|---|---|---|---|
| Structural Learning | Program synthesis, library learning, explicit rule revision | How to discover useful mechanisms from experience and turn them into reusable executable abstractions | Research needed |
| Self-Organizing | Artificial chemistry, local interaction, morphogenesis, digital evolution | How local organization becomes adaptive, task-useful computation rather than complexity for its own sake | Major research needed |
| Architecture Discovery | Algorithm search, program synthesis, evolutionary and quality-diversity search | What a candidate architecture language permits, how the searcher works, and how candidates are judged fairly | Major research needed |
| Association | Distributional semantics, semantic graphs, lexical relations, grammar induction | How to learn reliable relations, senses, and language structure without confusing co-occurrence with understanding | Research needed |
| 200 MB corpus | Several public-domain and openly licensed text collections exist | Which exact works meet human-authorship, quality, rights, diversity, and provenance rules | Source audit needed |

## 2. The boundaries between the four AIs

The four systems need distinct responsibilities. If their definitions overlap too much, we could end up building four variations of the same program-search engine.

### Structural Learning versus Architecture Discovery

**Structural Learning AI** should improve what it knows how to do inside a chosen computational framework. Its main products are reusable task concepts, mechanisms, procedures, and abstractions.

**Architecture Discovery AI** should search for the computational framework itself: what components exist, how they communicate, what memory they use, and how they update or learn.

A useful test is:
- If the system discovers a reusable sorting operation in its existing language, that belongs to Structural Learning.
- If it invents a different execution model, memory arrangement, or learning procedure for an agent, that belongs to Architecture Discovery.

Stitch is a strong reference for learning libraries of abstractions from programs. It does not by itself solve the more difficult problem of learning those programs from raw interaction or discovering an entire new agent architecture. The existing report should not treat library learning as a complete solution to experience-driven learning. See [R24], [R35], and [R61].

### Self-Organizing versus Association AI

**Self-Organizing AI** should study how the system's own computational organization develops through local interaction and environmental feedback.

**Association AI** should study how a system discovers and uses relationships between words, phrases, concepts, events, and patterns in its knowledge.

There is an important overlap in the literature: researchers have evolved chemical networks that perform associative learning. This means a chemical or self-organizing substrate is a possible candidate mechanism for association, but it does not mean the two Rebirth tracks are identical.

The boundary should be based on the main object being learned:
- Self-Organizing: the organization and functional structure of the computational system.
- Association: the relationships and structure of the information the system learns.

A future experiment might test whether a self-organizing substrate can implement an associative learner, but that should be a deliberate collaboration experiment after both tracks have independent baselines. See [R58] and [R59].

## 3. Structural Learning AI — audit

### What is supported

Program synthesis constructs programs from examples, constraints, or specifications. Library learning discovers abstractions that can be reused across programs. Stitch demonstrates that a carefully designed symbolic search can efficiently extract reusable abstractions from a corpus of existing programs.

Counterexample-guided inductive synthesis provides another useful pattern: propose a candidate, check it, receive a counterexample, and refine the candidate. This is a strong model for a trainer that can evaluate candidate mechanisms in a controlled environment. It also highlights a limitation: the synthesizer searches within a language or candidate space that has already been selected.

### What remains unclear

1. **Input representation:** Does the learner observe raw transitions, action/outcome traces, structured symbolic states, or demonstrations?
2. **Candidate mechanism formation:** How does it propose the first rule without being handed the rule format or correct conditions?
3. **Abstraction discovery:** How does it decide that several distinct experiences share one reusable mechanism?
4. **Exception handling:** When should it revise a rule, split it into context-specific rules, or reject it?
5. **Composition:** How does it combine small learned mechanisms without producing brittle procedures?
6. **Representation growth:** Can it invent new data structures or only new procedures?
7. **Search control:** How does it avoid searching a huge number of possible programs?
8. **Continual learning:** How does it keep useful older abstractions while correcting them?

The existing MECH-0 idea is a reasonable experiment hypothesis, not a complete answer. Its missing part is the mechanism proposal process. We need to compare program induction from input/output examples, induction from execution traces, active automata learning, causal intervention, and abstraction extraction from successful programs.

### Trainer decision

A custom symbolic environment is likely necessary for the first serious test because it lets us hide rules, control the observations, offer meaningful experiments, and evaluate unseen combinations exactly. A shared run logger and benchmark interface can still be reused.

The trainer should not reveal the hidden mechanism during an ordinary interaction. An evaluator may use the hidden rule to grade an action or generate counterexamples, but the agent must only receive the normal observation and outcome.

**Next research questions:** compare candidate mechanism representations, test which search method can discover them, determine how the agent selects informative experiments, and investigate how learned mechanisms can be compressed into a growing library.

## 4. Self-Organizing AI — audit

### What is supported

Self-organization is commonly discussed as ordered global patterns arising from interactions among system components. Artificial chemistry provides formal ways to study components and their reactions. Digital evolution offers environments in which executable entities can reproduce, vary, compete, and interact.

However, self-organization is a description of how system-level structure can arise. It does not automatically mean that the system learns useful tasks or develops general intelligence. The literature itself warns that the term can be stretched too far. See [R58].

A particularly relevant precedent evolved chemical networks that performed associative learning. The study used an explicit fitness function to reward networks that performed the target learning task. This is evidence that simple chemical networks can encode useful memory traces under evolutionary search. It is not evidence that unprompted local self-organization alone produces task-general intelligence. See [R59].

### What remains unclear

1. What exactly is a component: a symbol, executable rule, data structure, process, or something else?
2. What is the substrate: a graph, spatial grid, reaction system, shared medium, or hybrid?
3. What kinds of interaction are allowed?
4. Can components create, modify, join, specialize, divide, or disappear?
5. What information can an individual component access?
6. How does useful behavior persist when its supporting structure changes?
7. What drives adaptation: local signals, ecological consequences, replication, external selection, or a combination?
8. How do components receive useful feedback without a centralized controller assigning every change?
9. How do we tell stable functional organization from a complicated but useless arrangement?
10. Can the system recover when an important structure is removed?

A critical research issue is the distinction between **local computation** and **the outer training process**. A system may use local reactions internally while an evolutionary algorithm selects whole candidates using a global score. That can be useful, but the two levels must be named and measured separately.

### Trainer decision

A custom environment is likely necessary. It should allow the agent's components to interact, consume limited resources, experience environmental changes, and produce measurable task outcomes. The task world must not directly assemble the desired organization for the agent.

The shared benchmark harness can record populations, component changes, interaction events, memory, runtime, and task outcomes. The simulator itself probably needs to be specific to the chosen substrate.

**Next research questions:** compare graph, spatial, and reaction substrates; study the local feedback and credit-assignment problem; define the outer adaptation process; and find useful measures of functional organization and long-run adaptability.

## 5. Architecture Discovery AI — audit

### What is supported

AutoML-Zero demonstrates that evolutionary search can discover complete learning algorithms from low-level mathematical operations. But an important result is that the search recovered neural networks trained by backpropagation. It therefore demonstrates the power of algorithm search, not a ready-made non-neural solution for Rebirth. See [R32].

Quality-diversity methods help preserve different high-performing designs instead of retaining only one winner. A 2025 survey reviews several algorithm families, applications, and current challenges. The method still depends on a designer choosing the behavior or feature dimensions used to measure diversity. See [R34] and [R60].

### What remains unclear

1. What is the smallest unit of a candidate architecture?
2. Is an architecture described as a graph, an executable program, a set of interacting components, or a hybrid?
3. What operations can candidates use?
4. What memory structures can candidates invent?
5. Can candidates change their own update rules?
6. What makes two architectures meaningfully different?
7. How are invalid or non-terminating candidates rejected?
8. How much evaluation is enough before keeping or deleting a candidate?
9. Can the discoverer transfer a candidate across different task families?
10. How does the search process itself improve, and what remains fixed in the outer loop?

There is a bootstrap boundary: the first discoverer must be designed by us. Its search language and selection strategy restrict what it can discover. The project should make that limitation explicit rather than suggesting that the first version has removed all human design bias.

### Trainer decision

This track needs a custom executable architecture language and a sandbox evaluator. It does not necessarily need a conventional standalone trainer. The evaluator can use the shared benchmark suite, but must run each candidate in isolation with time, memory, and operation limits.

The search should evaluate candidates across several task types, seeds, and held-out environments. A candidate must not be selected only because it overfits one benchmark or exploits a flaw in the evaluator.

**Next research questions:** compare graph-based and program-based architecture languages; study safe candidate execution; define fair search budgets; test quality-diversity descriptors; and determine how to evaluate transfer, reliability, and resource cost.

## 6. Association AI — audit

### What is supported

Distributional semantics, lexical resources, semantic networks, and graph-based language systems provide substantial foundations. A typed graph is a plausible representation, but it is not the only option. AAI should compare explicit relational graphs, hypergraphs, symbolic association tables, distributional vectors, and hybrid designs.

A major caution is word-sense induction. A 2025 ACL paper found that, on its proposed evaluation setting, the tested unsupervised methods did not beat a simple one-cluster-per-word baseline. The authors also identify evaluation problems in existing sense-induction datasets. This is a strong warning against assuming that AAI can easily separate every word into its correct meanings. It is a result from that study and benchmark, not a universal theorem about all methods. See [R64].

Grammar is another separate problem. A systematic review identified 43 studies, including 33 original computational implementations, and found a gap between some theoretical accounts of usage-based, incremental acquisition and many computational approaches to formal, hierarchical grammar induction. Other work shows that grammar induction from untagged words can be feasible with enough text and suitable models. The lesson is not that grammar is impossible, but that it needs a real learning design and independent evaluation. See [R62] and [R63].

### What remains unclear

1. What is AAI's fundamental memory unit: an edge, a relation event, a context, a reusable pattern, or a combination?
2. Does it learn a graph directly, or does it learn associations first and construct a graph as an inspectable view?
3. How does it separate direct evidence from inferred multi-hop relationships?
4. How are contradictory examples stored and used?
5. How does it decide whether two uses of a word represent one sense or multiple senses?
6. Does it learn associations incrementally while reading, in offline consolidation stages, or both?
7. How does it learn grammar and compositional meaning?
8. How does it generate sentences without simply copying training phrases?
9. How does it balance discovering many associations with precision and usefulness?
10. Which neural and non-neural alternatives are worth testing, given that AAI does not share the strict non-neural rule of the first three systems?

### Trainer and data decision

AAI clearly needs a corpus ingestion and evaluation pipeline. It does not yet follow that it needs a separate simulation trainer. A shared harness plus held-out linguistic tasks may be enough for its first learning experiments. Controlled synthetic language environments could later help isolate word order, ambiguity, relation extraction, and compositionality.

The most important experiment is not simply measuring how many edges it creates. It must measure whether the relationships are supported, correctly typed, contextually appropriate, and useful for later language tasks.

**Next research questions:** compare representation families, inspect existing non-neural lexical and grammar induction methods, design a reliable sense evaluation, and test the relationship between association learning and language generation.

## 7. The 200 MB human-authored English corpus

### First, define the requirement precisely

For planning, define the target as **200,000,000 bytes of cleaned, uncompressed UTF-8 English text**. This is decimal 200 MB. Metadata, manifests, source files, and compressed archives do not count toward the text total.

The content should be originally authored by humans. Digitization or transcription does not change the original authorship, but machine-generated paraphrases, synthetic text, and unverified generated corrections should not silently enter the corpus.

### Candidate source families

| Source | What makes it useful | Important limitation |
|---|---|---|
| Project Gutenberg | Public-domain printed works, proofreading requirements, and a wide range of book-like sources | Legacy exceptions exist; works are historically skewed; each work's status and header must be checked |
| ELTeC English | A documented 100-title English novel collection with public-domain texts and an explicit license for its markup | Narrow in genre and too small to be the whole corpus |
| Wikisource | A large library of previously published source texts with human-maintained transcription and source context | Attribution and share-alike requirements apply to contributor transcriptions; historical text dominates |
| Harvard Library Public Domain Corpus | A large pool of public-domain digitized books with bibliographic metadata | Access is by request, use is restricted to non-profit educational and research use, and Harvard does not guarantee every copyright determination |
| Common Corpus | Very large, multi-source collection with document-level licensing and metadata fields | Contains code, structured knowledge verbalizations, mixed web material, and machine-processed text; only individually screened source collections should be considered |
| Corpus of Late Modern English Texts | 34 million words from several genres and a defined historical period | Its CC BY-NC-SA license includes non-commercial and share-alike conditions |

These sources are candidates for investigation, not blanket approval. Their policies, data cards, or collection documentation support different levels of provenance and rights information. See [R55]–[R57] and [R66]–[R70].

### Important distinction: authorship versus transcription

A novel written by a human in the nineteenth century remains human-authored when a volunteer digitizes it. The digitization process should still be recorded because OCR, normalization, spelling modernization, and editorial intervention can change the text.

For strict corpus quality:
- prefer human-proofread plain text or verified transcriptions;
- preserve the original source or source scan reference;
- do not silently accept machine-generated rewrites;
- record all normalization and cleaning operations;
- sample-check the final text against the source;
- retain a copy of the original digital file as well as the cleaned version.

### A likely source strategy, not yet a final decision

A sensible investigation is to use Project Gutenberg and Wikisource as candidate sources for verified historical works, ELTeC as a small curated benchmark, and selected open-licensed or public-domain contemporary material to reduce the historical-style bias.

Common Corpus may be useful as a source index because its data card describes per-document metadata such as language, creator, license, date, and text. But its six collections are not equivalent. For example, code, structured semantic statements, and web discussions should not automatically count as original human-authored prose. The actual source records and text transformation history must be inspected before inclusion.

The Harvard corpus is scientifically interesting, but its stated request and non-profit educational/research terms make it a poor default for a project that may later become commercial. We should not build a core dataset around access terms that may conflict with Rebirth's future plans.

### Corpus acceptance checklist

A work should enter the final corpus only if we can record:
- title, author, and source creator;
- publication date and edition where known;
- evidence of original human authorship;
- original source and retrieval location;
- license or public-domain basis;
- language and historical period;
- genre or subject;
- original file hash and cleaned file hash;
- OCR or transcription method and quality checks;
- exact text byte count;
- every transformation applied.

Keep works as independent documents. Evaluation splits should be made by whole work and, where feasible, by author. Random sentence splitting risks placing very similar sentences from the same book in both training and test sets.

### A corpus can be human-written and still be biased

A collection made almost entirely of nineteenth-century published books may be entirely human-authored but still teach AAI a narrow and historically dated version of English. The corpus statement must describe genre, period, regional variety, style, source type, and known limitations. The data-statement literature recommends documenting curation rationale, sources, language varieties, preprocessing, quality, and limitations. See [R65].

## 8. Revised trainer map

The current best research hypothesis is:

| AI | Likely training instrument | Why |
|---|---|---|
| Structural Learning | Custom symbolic environment plus shared evaluation harness | Must hide mechanisms, allow experiments, and test reusable rules |
| Self-Organizing | Custom substrate simulator/environment plus shared logging | Local interaction and environmental consequences are part of the proposed computation |
| Architecture Discovery | Architecture description language and sandbox evaluator | Candidate architectures must execute safely and be compared under equal budgets |
| Association | Corpus pipeline plus held-out linguistic benchmarks; simulator only if needed | The core learning source is text, while evaluation can begin with controlled language tasks |

These are provisional decisions. We should test whether any existing tool or benchmark can replace a custom component before building it.

## 9. What this audit changes

1. None of the four AIs should be declared ready to build yet.
2. Structural Learning has the clearest path to a narrow falsifiable experiment, but its mechanism-discovery method remains unresolved.
3. Self-Organizing requires the most foundational work on local adaptation and useful organization.
4. Architecture Discovery requires a precise candidate language and evaluator before any search algorithm can be meaningful.
5. Association must treat grammar and word-sense induction as hard research problems, not simple add-ons to a graph.
6. The 200 MB corpus should be a curated collection of audited works, not an arbitrary bulk download.
7. The first three systems remain non-neural at their core; Association AI's architecture remains open to evidence-based comparison.

## 10. Recommended research sequence

The next research sessions should be:

**Session 04 — Structural Learning deep dive**
Compare program synthesis, library learning, active automata learning, trace-based induction, causal mechanisms, and counterexample-guided revision. End with two or three concrete candidate learning loops and a trainer comparison.

**Session 05 — Self-Organizing deep dive**
Compare artificial chemistry, graph rewriting, cellular automata, compartmental systems, and digital ecosystems. Focus on local adaptation, memory, feedback, and functional emergence.

**Session 06 — Architecture Discovery deep dive**
Compare executable architecture graphs and program languages, search methods, quality-diversity, evaluator design, resource budgets, and meta-search limits.

**Session 07 — Association AI and corpus strategy**
Compare relational graph, hypergraph, distributional, symbolic, and hybrid learners. Research grammar acquisition and sense induction. Build the exact corpus source shortlist and per-work acceptance protocol.

These sessions should produce competing designs and explicit decisions, not just longer descriptions of the same initial idea.

**Audit conclusion:** We now have a clearer map of what the research actually supports and what remains unknown. The work is not to start coding yet. It is to turn each unknown into a research question with competing approaches, evidence, and a decision test.
