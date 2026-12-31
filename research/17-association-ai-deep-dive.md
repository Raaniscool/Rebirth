# 17 — Association AI Deep Dive: Learning Connections, Language Structure, and the 200 MB Corpus

**Research session:** 07  
**Status:** Historical candidate comparison and corpus plan. Document 18 supersedes the earlier hybrid preference: begin with count/PPMI and add components only when ablations justify them. No implementation or corpus assembly is approved.  
**Question:** Can an AI discover a large number of useful, evidence-backed relationships from human-written English, organize them by context, retrieve indirect connections, and use what it learned to produce understandable language?

## 1. Executive conclusion

Association AI should not be defined as a machine that creates the maximum possible number of links. That objective would reward noise. The actual target is a system that discovers **many useful, diverse, and well-supported associations**, knows the context in which they apply, and can use them in later tasks.

The research identifies four candidate architecture families:

1. **Sparse Distributional Memory (SDM):** builds explicit word/phrase-to-context statistics, potentially using measures such as positive pointwise mutual information (PPMI). It is a non-neural baseline with transparent evidence counts.
2. **Typed Associative Knowledge Graph (TAKG):** stores words, senses, phrases, concepts, and events as typed nodes connected by typed, evidence-backed relationships.
3. **Spreading-Activation Associative Memory (SAAM):** retrieves related concepts by activating a starting set of nodes and propagating activation through selected relations with decay and limits.
4. **Predictive Language Association Model (PLAM):** learns statistical or neural representations that predict words and sequences from context. It can capture associations useful for generation but does not automatically provide explicit relation types or evidence provenance.

A fifth option, a **hybrid associative architecture**, combines the strongest parts of these approaches: a distributional learner proposes candidates, an explicit association store preserves evidence and context, a retrieval mechanism explores selected paths, and a separate sequence/grammar mechanism supports language generation.

**Current leading research hypothesis:** investigate a hybrid system with explicit evidence-backed associations as its inspectable memory, sparse distributional statistics as one association-discovery method, and a separate sequence-learning subsystem. Test spreading activation as a retrieval method. Include neural predictive models as fair comparison candidates because Association AI is not restricted to a non-neural core.

This is not a claim of novelty. Distributional semantics, lexical networks, word-sense induction, associative retrieval, and grammar induction all have substantial prior art. The research opportunity is in the exact learning loop and how well it can combine broad association discovery, contextual accuracy, provenance, indirect reasoning, and language use.

## 2. Define what AAI is meant to learn

### 2.1 Association

An association is a relationship between two or more representations that is supported by evidence from one or more contexts.

An association is not automatically:
- a fact;
- a causal relationship;
- a definition;
- a synonym;
- a logical implication;
- a relationship that applies in every context.

For example, the words "smoke" and "fire" often occur together and have a meaningful association. That does not mean every mention of smoke proves a fire exists. The system must distinguish evidence of co-occurrence from evidence of a typed relationship.

### 2.2 The core learning object

A useful candidate record should contain:

- source and target representations;
- relation type;
- context in which the relation was observed;
- evidence document and sentence identifiers;
- source offsets or exact evidence locations;
- number of distinct documents and contexts supporting it;
- counterexamples or competing interpretations;
- whether it was observed directly or inferred through another association;
- discovery method and version;
- confidence or support estimate, with a defined calculation;
- date or corpus period, when available.

The system should preserve uncertainty and context rather than forcing every candidate into a permanent yes/no edge.

### 2.3 Association strength versus truth

Repeated co-occurrence can support the claim that two terms are associated in a corpus. It cannot on its own prove a semantic, logical, or causal relation.

A useful architecture should label the strength and kind of evidence:
- direct co-occurrence;
- repeated phrase pattern;
- syntactic relation;
- manually curated lexical relation;
- relation inferred through a path;
- human association response;
- experimentally verified relationship in a controlled task.

These evidence types should never silently become interchangeable.

### 2.4 What does "as many connections as possible" mean?

Do not maximize the raw number of edges. A system could connect nearly every word to every other word and achieve a huge edge count while becoming useless.

The objective should instead measure several dimensions separately:
- number of distinct supported associations;
- precision of accepted associations;
- recall against held-out known relationships;
- diversity of relation types;
- coverage across vocabulary and contexts;
- usefulness of multi-hop paths;
- ability to discover associations not explicitly present as adjacent phrases;
- memory and retrieval cost.

The ideal system discovers a broad network without allowing weak evidence to contaminate reliable knowledge.

## 3. What current research says about word meaning

### 3.1 Distributional semantics

Distributional semantics studies how word meaning can be inferred from contexts of use. A common principle is that words appearing in similar contexts may have similar or related meanings.

Traditional models count how target words appear with context features and then transform these counts into weighted representations. PPMI is one common measure that emphasizes co-occurrences that are more informative than their independent frequencies would predict. Comparative evaluations of distributional semantic models study different context definitions, weighting schemes, and dimensionality choices. See [R54], [R48], [R49], and [R93].

A key warning: distributional similarity is not the same as a typed relationship. "Dog" and "cat" may have similar contexts, while "dog" and "bark" are associated in a different way. A representation that only measures similarity can confuse these relationship types.

### 3.2 Context window choices

A narrow window measures nearby word association. A wider window captures topical or document-level context. A syntactic context can record which grammatical roles words occupy rather than merely how close they are.

A single window size cannot capture every relationship. AAI should compare:
- local context around a word;
- sentence-level co-occurrence;
- phrase and dependency patterns;
- document-level context;
- repeated patterns across different works.

The model should record which context definition produced each association.

### 3.3 Concept induction and word senses

A word may have several meanings, and different words can express the same concept. These are related but distinct problems.

The 2024 EMNLP work on concept induction combines a local view around each lemma with a global view across the lexicon, treating words as having soft memberships in induced concepts. Its experiments use contextualized language models, so it is a useful comparison for how local and global evidence can complement each other, not a direct non-neural implementation recipe. See [R94].

A 2025 ACL study found that the unsupervised word-sense-induction methods it evaluated did not beat a simple one-cluster-per-lemma baseline on its proposed SemCor-derived evaluation. The authors also discuss how evaluation methodology changes results. This is a result for that study and setup, not a proof that sense induction is impossible. It is strong evidence that AAI should not assume polysemy is easy to solve. See [R64] and [R95].

### 3.4 Word-in-context evaluation

Word-in-Context (WiC) tests whether the same word has the same meaning in two different sentences. Its developers created expert-curated labels because ordinary context-insensitive word representations cannot adequately distinguish different uses of the same word. See [R96].

This is a useful test for AAI because an association network may appear large and coherent while silently merging different meanings of the same word.

## 4. Candidate architecture A — Sparse Distributional Memory (SDM)

### Core idea

Build explicit count-based relationships between target words or phrases and their surrounding contexts.

A basic implementation could maintain:
- word and phrase counts;
- target-context co-occurrence counts;
- directional word-order counts;
- context-type statistics;
- weighted sparse vectors for each target.

A transformation such as PPMI can make informative contexts stand out relative to raw frequency.

### Learning process

1. Read a document while preserving sentence and paragraph boundaries.
2. Identify target words, phrases, and context features.
3. Count co-occurrence at multiple context scopes.
4. Compute association statistics.
5. Retain top candidate contexts under a bounded memory policy.
6. Compare target representations to discover similarity and indirect relationships.
7. Recompute or incrementally update statistics as new documents arrive.

### Strengths

- Transparent: counts and context features can be inspected.
- Non-neural and relatively straightforward to implement.
- Efficient baseline for measuring distributional relationships.
- Can process a large text collection incrementally.
- Makes it easier to discover which contexts contributed to a candidate association.

### Weaknesses

- Co-occurrence is not enough to identify relation type.
- High-frequency words can become uninformative hubs.
- Results depend strongly on context definition and weighting.
- Static representations can collapse different senses of a word.
- It does not directly learn sentence grammar or generate fluent language.

### Assessment

SDM should be a required baseline and may become one part of AAI's core. It is not sufficient as the entire architecture if the goal includes context-sensitive semantic memory and language generation.

## 5. Candidate architecture B — Typed Associative Knowledge Graph (TAKG)

### Core idea

Represent information as a graph with different kinds of nodes and different kinds of relationships.

Candidate node types:
- surface word form;
- normalized lemma;
- word sense;
- phrase;
- concept;
- event;
- entity;
- grammatical or semantic role;
- recurring language pattern.

Candidate edge types:
- occurs-near;
- appears-before / appears-after;
- modifies;
- subject-of / object-of;
- is-a;
- part-of;
- used-for;
- has-property;
- similar-context-to;
- contrasts-with;
- participates-in-event;
- paraphrase-of.

The system should not create causal edges such as causes, prevents, or enables from co-occurrence alone. Those require stronger evidence and separate evaluation.

### Learning process

1. Extract text units and context evidence.
2. Propose candidate typed relationships from repeated contexts and patterns.
3. Attach evidence and provenance to every proposal.
4. Keep uncertain or ambiguous relations as hypotheses.
5. Compare supporting and contradicting contexts.
6. Create separate sense nodes when the evidence supports different meanings.
7. Preserve rejected and revised candidates in an audit history.
8. Allow reliable nodes and relations to participate in multi-hop retrieval.

### Strengths

- Highly inspectable and explainable.
- Can represent different relationship types explicitly.
- Supports multiple senses and context-specific relations.
- Preserves evidence paths.
- Supports multi-hop exploration and graph visualization.
- Can integrate human-curated lexical resources as external references.

### Weaknesses

- Graphs can grow very large and expensive to query.
- Candidate edge extraction is difficult.
- Polysemy can create incorrect links between senses.
- Multi-hop paths can become semantically misleading.
- A graph can store knowledge without having a robust way to use it.
- If confidence is based only on frequency, duplicated or correlated evidence can inflate it.

### Assessment

TAKG is a strong candidate for AAI's inspectable memory. It should not be assumed to be the complete learning algorithm. The difficult part is deciding which relationships to create, what evidence they require, and how to revise them.

## 6. Candidate architecture C — Spreading-Activation Associative Memory (SAAM)

### Core idea

Start from one or more activated concepts and allow activation to spread across selected association links. Neighboring concepts receive part of the activation, and the process repeats for a bounded number of steps.

This idea has been studied in models of lexical retrieval and semantic memory. A classic account of speaking describes a network with concept, lemma, and word-form nodes connected by labelled links. Activation begins at a concept and spreads toward lexical items, with candidate words competing for selection. See [R97].

### Candidate retrieval loop

1. Receive a query or intended concept.
2. Activate its matching concept, sense, or word nodes.
3. Follow allowed relationship types.
4. Reduce influence as paths become longer or weaker.
5. Track the path and evidence behind each activated candidate.
6. Rank candidates using context and relation compatibility.
7. Return direct and indirect associations separately.

### Strengths

- A natural mechanism for exploring indirect relationships.
- Supports associative recall and candidate generation.
- Can be efficient when the graph is indexed and traversal is bounded.
- Makes it possible to inspect which path activated a candidate.
- Can combine direct and indirect associations.

### Weaknesses

- Activation can spread through noisy hubs.
- Weak edges can create unrelated chains.
- Repeated loops can amplify the same evidence.
- The activation rule is itself a designed algorithm.
- Spreading activation does not automatically establish reasoning or truth.
- An activated word is not necessarily the correct word for the current sentence.

### Assessment

SAAM is promising as a retrieval mechanism over a separate association memory. It should be evaluated with different edge-type restrictions, path-length limits, and decay rules. Do not assume it should also be responsible for learning the graph.

## 7. Candidate architecture D — Predictive Language Association Model (PLAM)

### Core idea

Learn representations and sequence patterns by predicting words or other language units from context. The family includes:
- simple n-gram and variable-order Markov models;
- neural predictive word representations such as word2vec;
- recurrent or transformer-based language models trained from scratch.

Mikolov et al.'s word2vec paper introduced efficient predictive architectures for learning word representations from large text collections. This is a useful baseline for learning broad context associations, but dense word vectors do not automatically preserve typed relations or source evidence. See [R98].

### Strengths

- Directly learns statistical relationships useful for word selection.
- Can learn word order and some local syntactic regularities.
- Predictive objectives provide measurable training signals.
- Neural variants can learn distributed representations that combine many context features.
- Offers a strong comparison against explicit association memory.

### Weaknesses

- Dense representations can be difficult to inspect.
- A model may predict plausible text without storing explicit, verifiable associations.
- Similarity and relation type remain distinct problems.
- Small data and limited compute constrain model scale.
- A generated sentence may be statistically likely without being factually supported by the corpus.
- A standard neural language model does not satisfy the project's original idea of a distinct association-driven system merely because it has learned many weights.

### Assessment

Because AAI is not subject to the non-neural constraint, neural predictive models deserve a fair comparison. They should not be assumed to be the answer. Compare them with count-based and graph-based systems under the same corpus, data splits, and resource budgets.

## 8. Candidate architecture E — Hybrid Associative Learner

### Core idea

Separate discovery, memory, retrieval, and language construction instead of expecting one data structure to perform every job.

A possible arrangement:

1. **Corpus reader:** preserves documents, sentences, paragraphs, authorship, dates, and provenance.
2. **Language-unit extractor:** detects word forms, lemmas, phrases, and recurring sequences.
3. **Distributional association engine:** calculates co-occurrence and context evidence.
4. **Relation proposal engine:** proposes typed relationships from co-occurrence, syntax, and repeated patterns.
5. **Associative memory:** stores nodes, edges, contexts, supporting evidence, and counterevidence.
6. **Sense and concept manager:** maintains competing interpretations and soft memberships where necessary.
7. **Associative retrieval:** uses bounded spreading activation and relation-constrained path search.
8. **Sequence and grammar learner:** learns ordering, phrase structures, and compositional patterns from the corpus.
9. **Language constructor:** selects words and structures to express an intended meaning.
10. **Evidence auditor:** checks whether a proposed relation or statement is actually supported by stored evidence.

These are functional roles, not a requirement that the final system contain exactly ten modules.

### Why this is promising

- It separates raw statistical evidence from semantic interpretation.
- It provides an inspectable memory without discarding distributional evidence.
- It allows indirect association retrieval without treating every path as a fact.
- It acknowledges that grammar and semantic association are related but distinct.
- Each subsystem can be removed in an ablation experiment.

### Main risk

The hybrid can become a pile of conventional methods with a new name. We must test whether the interactions between these mechanisms produce measurable improvements over each part alone.

## 9. AAI learning loop

The following is a candidate loop to investigate:

1. **Ingest:** read a source document and retain its metadata and boundaries.
2. **Normalize:** produce tokens, lemmas, phrases, and alternative normalized forms while preserving the original text.
3. **Observe contexts:** collect local, sentence-level, syntactic, and document-level context evidence.
4. **Discover patterns:** identify repeated sequences, co-occurrences, and grammatical roles.
5. **Propose relations:** generate candidate typed associations.
6. **Preserve ambiguity:** maintain different possible senses or concepts instead of merging uncertain uses.
7. **Record evidence:** attach source documents, contexts, frequency, distinct-document counts, and counterevidence.
8. **Evaluate candidates:** compare relationship predictions with held-out contexts and external benchmarks.
9. **Revise memory:** split, merge, weaken, retype, or reject associations based on new evidence.
10. **Consolidate:** preserve useful general patterns and reduce redundant or low-value records.
11. **Retrieve:** use direct associations and bounded multi-hop paths in response to a query or language-generation goal.
12. **Construct language:** combine retrieved concepts with learned sequence and grammar patterns.
13. **Check support:** distinguish a sentence that is grammatically plausible from one whose claims are supported by the corpus.
14. **Continue learning:** repeat as new documents or interaction evidence arrive.

This loop is a research hypothesis. We must determine which operations need to happen online, which can be batched, and which should be revised after experiments.

## 10. Grammar and language generation are separate research problems

An association graph alone will not produce competent language.

To construct a sentence, AAI needs to learn:
- word order;
- phrase boundaries;
- grammatical roles;
- agreement and inflection;
- recurring sentence patterns;
- composition of phrases into larger meanings;
- how context changes lexical choices.

A 2021 systematic review identified 43 studies of unsupervised grammar induction, including 33 original implementations. It found that many computational systems treated grammar as a formal hierarchical system that could be induced from text, while other theories and evidence suggest that usage-based, incremental sequence learning is important. See [R62].

A 2024 paper argues that language acquisition is not equivalent to simply reverse-engineering a string-generating grammar from written examples, because actual language use is shaped by many non-grammatical systems. This is a useful caution about what our corpus can and cannot teach. See [R104].

### Candidate language-generation approaches

- **N-gram / variable-order model:** a transparent baseline for local word order and phrase continuation.
- **Induced grammar:** learns reusable phrase and sentence structures from examples.
- **Graph-guided generation:** chooses concepts and relations from the association memory, then expresses them using learned sequence structures.
- **Neural predictive generator:** a small model trained from scratch as an optional comparison.

The first objective should be simple, understandable sentences that express learned relationships. Do not measure success solely by grammaticality; a fluent sentence can be semantically empty or unsupported.

## 11. Trainer and evaluation decision

### Decision

**A corpus ingestion and experiment pipeline is required. A separate dynamic simulator is not currently necessary for the main AAI learning process.**

AAI's core experience comes from reading human-written language. A shared run harness can manage corpus versions, seeds, model configurations, resource measurements, and evaluations.

A small synthetic-language generator may still be useful as an optional diagnostic environment. It can create controlled examples with known hidden word-order or relation rules, making it possible to test whether AAI discovers a rule rather than merely memorizing a natural-language benchmark.

### Required pipeline components

1. Source manifest and rights check.
2. Document and metadata parser.
3. UTF-8 validation and text cleaning.
4. Language and authorship/provenance review.
5. Exact and near-duplicate detector.
6. Train/validation/test partitioning by work and, where practical, author.
7. Corpus versioning and content hashes.
8. Association-model trainer.
9. Evaluation runner with locked datasets.
10. Memory, runtime, and output-quality reports.

The pipeline must preserve the relation between each training text and its source metadata. The learning system should be able to trace an association back to its supporting contexts.

### Evaluation tasks

**A. Free association:** given a word, retrieve human-provided associates and measure ranking quality. SWOW-EN18 is a possible research benchmark, but its current release uses CC BY-NC-ND 3.0 and must not be included in the core corpus or a commercial-use training set without separate permission.

**B. Word-in-context:** determine whether two uses of the same word have the same meaning. WiC provides expert-curated sentence pairs.

**C. Sense and concept induction:** test whether the system can preserve distinctions among different word senses and group words expressing related concepts. Use the MASC sentence corpus and other documented evaluation data only after checking their terms and split design.

**D. Typed relation discovery:** evaluate relations against curated resources such as Open English WordNet, while recognizing that WordNet covers selected lexical relations rather than every association humans make.

**E. Grammar and structure:** use annotated corpora such as Universal Dependencies English EWT for syntax diagnostics. The annotations are CC BY-SA 4.0, but the underlying source text has separate copyright origins; do not treat the annotation license as automatically licensing every underlying text for the 200 MB corpus.

**F. Sequence prediction:** measure held-out next-word, next-phrase, or sequence prediction for statistical and neural predictive models.

**G. Sentence construction:** evaluate grammaticality, semantic coherence, relation preservation, and evidence support separately. Use human judgments for a sample of outputs rather than relying only on automated similarity to reference sentences.

**H. Generalization:** hold out entire works, authors, and source collections when possible. Sentence-level random splits can leak nearly identical writing from the same source into training and testing.

## 12. The 200 MB human-authored English corpus

### 12.1 Exact target

Define the target as **200,000,000 bytes of cleaned, uncompressed UTF-8 English text**. This is decimal 200 MB, not 200 MiB.

The count includes accepted human-authored text only. It excludes:
- XML or HTML tags;
- source metadata and manifests;
- annotations and parse trees;
- software, code, and tables;
- spoken transcripts;
- machine-generated or machine-translated material;
- duplicated text;
- license boilerplate and website navigation.

Retain the original source files separately from the cleaned text. The corpus manifest and source archives do not count toward the 200 MB target.

### 12.2 What "human-written" means

A document qualifies when there is evidence that the actual prose was authored by a human. Digitization of a printed human-authored work is acceptable, provided the transcription is checked and transformations are recorded.

A transcribed conversation is human-produced language but is not human-written text. Because the current target is specifically human-written text, spoken transcripts should be kept out of the main 200 MB count.

Exclude machine-generated text, synthetic paraphrases, and machine translations unless we later create a separately labelled diagnostic dataset.

### 12.3 Preferred source strategy

The most promising initial mix is:

**Anchor source — Open American National Corpus (OANC)**

The OANC contains roughly 15 million words of contemporary American English and is described by its project as open and unrestricted for use and redistribution. Its contents include both written material and spoken transcripts. The written subset contains multiple types of texts, including technical writing, fiction, travel material, letters, nonfiction, and journal text. The written component is the relevant part for the 200 MB project; spoken transcripts must be excluded from the main corpus. See [R99] and [R100].

The OANC project's contribution criteria specify that materials were originally produced in or after 1990, the authors or speakers are native speakers of American English, contributors own the copyright or the material is public domain, documents should have at least 1,000 words, and the content should mainly consist of language rather than tables or formulas. These are unusually useful provenance rules. However, the OANC's American-English and contributor criteria are a specific sampling choice, not a balanced representation of all English varieties. See [R100].

**Historical and literary source — Project Gutenberg**

Project Gutenberg accepts digitized written works that are not restricted by US copyright, and it requires source evidence and proofreading. Its collection includes books and other written forms such as manuals, pamphlets, periodicals, travelogues, theses, journals, and chapbooks. See [R55]–[R57].

Important cautions:
- Gutenberg's current policy acknowledges that older parts of the collection may differ from current policy.
- Some books were distributed by permission from a copyright holder; the permission may not extend to all downstream users.
- The individual ebook's license must be checked.
- For bulk access, follow the official harvest or mirror instructions instead of scraping the human-facing site. See [R56].

**Curated historical subset — ELTeC English**

ELTeC-eng contains 100 English novels, with public-domain source texts and CC BY 4.0 textual markup. It is carefully documented and useful for evaluating literary language. It is too narrow and small to serve as the entire corpus. Check for duplicate works already obtained from Project Gutenberg before including any of its source text. See [R66].

**Other potential additions**

Other human-authored works may be included if their author, source, license, and transformation history are clear. A candidate must be checked individually. Do not add a source merely because its dataset card says "open" or "English."

### 12.4 Candidate sources that need special treatment

**Small World of Words (SWOW-EN18):** contains human-provided free associations for more than 12,000 cue words and more than 80,000 participants. It is excellent for measuring whether AAI discovers associations that resemble human judgments, but it is not long-form prose. The released data use CC BY-NC-ND 3.0. Treat it as a separate optional research benchmark, not part of the 200 MB corpus or a future commercial-use training set unless permission and license implications are resolved. See [R93].

**MASC:** the Manually Annotated Sub-Corpus contains about 500,000 words of contemporary American English in a broad range of genres and has manually produced or validated linguistic annotations. A sentence corpus includes WordNet 3.1 sense annotations for 114 selected polysemous words. This is valuable for evaluation and diagnosis, not a substitute for the larger training corpus. See [R101] and [R102].

**Open English WordNet:** a lexical resource, not a prose corpus. It is released under CC BY 4.0 and can serve as an external lexical reference or baseline. Keep it separate from raw corpus training so that we can measure what AAI discovers from text rather than what it was given as a dictionary. See [R103].

**Wikisource:** its user contributions are generally under CC BY-SA 4.0 and GFDL, with source-text copyright requiring separate attention. It may be useful, but contributor history and share-alike obligations add complexity. It should not be part of the initial corpus until the project has a source-specific policy. See [R68].

**OpenStax:** its textbooks are under CC BY-NC-SA 4.0, which prohibits commercial use and imposes share-alike conditions. If Rebirth may eventually be commercial, exclude this source from the core corpus unless a separate permission is obtained. See [R105].

**PubMed Central:** only the Open Access Subset provides programmatic full-text access for bulk use. Individual article licenses still matter. If scientific writing is included, select articles with compatible rights such as CC BY or CC0 and record article-level terms. Do not bulk-download other PMC full-text articles. See [R106].

### 12.5 Corpus diversity

A 200 MB corpus can still be poor if it contains mostly one author, one period, or one genre.

Track and report:
- author and contributor diversity;
- original publication period;
- genre and subject;
- regional variety of English;
- formal versus informal style;
- fiction versus nonfiction;
- contemporary versus historical language;
- source platform and source collection.

A candidate allocation should be determined after measuring what the accepted sources actually contain. Do not invent percentage targets before the audit. Make the source distribution visible and adjust it deliberately.

### 12.6 Cleaning and quality rules

- Preserve sentence and paragraph boundaries.
- Keep punctuation, capitalization, dialogue, headings, and meaningful formatting.
- Remove website headers, page navigation, advertisements, and irrelevant boilerplate.
- Record handling of footnotes, tables, lists, and quotations.
- Do not modernize spelling silently.
- Do not rewrite grammar to make historical texts sound contemporary.
- Preserve the original source file and hash.
- Store the cleaned file and its hash separately.
- Maintain a log of every transformation.
- Run exact and near-duplicate detection across the complete collection.
- Sample-check OCR or transcription against the source where scans are available.

### 12.7 Per-document manifest

Every work must have:
- stable source identifier;
- title and author;
- author or contributor evidence;
- publisher or original source;
- publication date and edition where known;
- source URL and retrieval date;
- genre, subject, and language variety;
- written-text confirmation;
- rights basis and license;
- transcription or digitization method;
- quality review result;
- original byte count;
- cleaned byte count;
- source hash and cleaned hash;
- duplicate-check result;
- cleaning log.

### 12.8 Corpus acceptance gate

Do not call the corpus complete until:
- accepted text totals exactly 200,000,000 bytes or exceeds that target with a separately documented final size;
- every work has a complete manifest record;
- the original prose is demonstrably human-authored;
- rights review is complete for the intended uses;
- spoken transcripts and generated text have been excluded from the main corpus;
- language and text-quality checks pass;
- exact and near duplicates have been reviewed;
- author, period, genre, and variety coverage is reported;
- training and held-out documents are separated by source and, where practical, author;
- a clean rebuild from the manifest has been tested.

## 13. Proposed benchmark and baseline suite

### Association discovery
- raw co-occurrence counts;
- PPMI-based sparse distributional model;
- a typed relation extraction baseline;
- graph-based association learner;
- human association norms, where license permits.

### Context and ambiguity
- one-node-per-word baseline;
- context-sensitive word-sense induction;
- WiC expert-labelled pairs;
- MASC WordNet sense annotations for the selected words;
- context-specific graph versus shared word-node ablation.

### Retrieval and multi-hop paths
- direct-neighbor ranking only;
- unrestricted spreading activation;
- relation-constrained spreading activation;
- bounded graph path search;
- source-evidence-aware path ranking.

### Language construction
- n-gram or variable-order Markov baseline;
- grammar induction baseline;
- graph-guided sentence construction;
- small neural predictive model trained from scratch;
- hybrid association plus sequence learner.

### Main measurements

| Measurement | What it tests |
|---|---|
| Association precision | How many retained associations are supported? |
| Association recall | How many known target relationships are discovered? |
| Relation-type accuracy | Does the model distinguish similarity, part-whole, taxonomic, syntactic, and other relations? |
| Context sensitivity | Does it distinguish different uses of the same word? |
| Evidence traceability | Can each association be traced to documents and contexts? |
| Contradiction handling | Can it retain competing interpretations and revise a weak relation? |
| Multi-hop usefulness | Are indirect associations meaningful and relevant? |
| Grammar diagnostics | Does it learn word order and phrase structure? |
| Sequence prediction | Can it predict held-out word and phrase continuations? |
| Semantic coherence | Does the output preserve the intended meaning? |
| Evidence support | Are factual claims in generated text supported by the corpus? |
| Generalization | Does it transfer across unseen documents, authors, and contexts? |
| Resource cost | What are the storage, runtime, and memory costs? |

## 14. Failure criteria

The current hybrid candidate should be revised if:
- its graph contains many unsupported associations;
- multi-hop retrieval produces unrelated paths;
- it cannot distinguish major word senses on held-out evaluation;
- its typed graph does not outperform a simple distributional baseline where explicit relations should help;
- it requires curated lexical data to solve every relation task;
- its output is fluent but semantically empty or unsupported;
- its language generator merely copies long source phrases;
- its results collapse when evaluation is split by author or source;
- memory growth makes retrieval impractical;
- neural predictive baselines outperform it substantially on the target capabilities at similar resources, without a compensating advantage in inspectability, evidence, or controllability.

If a simple sparse model performs best at discovering associations, retain it. If the graph provides the clearest useful memory but a neural sequence model gives better language construction, keep the subsystems separate and compare their combined cost. Do not force every capability into one mechanism.

## 15. Research decision

**Current leading architecture hypothesis:** a hybrid associative learner with:
- sparse distributional association discovery;
- typed, evidence-backed associative memory;
- context and sense tracking;
- bounded spreading activation for retrieval;
- separate sequence and grammar learning for language construction.

**Trainer decision:** a corpus ingestion and experiment pipeline is required. A separate dynamic simulator is not necessary for the main learning process. A small synthetic language generator is useful as an optional diagnostic environment.

**Corpus source direction:** investigate the written portion of OANC as the contemporary-English anchor; use individually audited Project Gutenberg works for historical and literary diversity; consider selected ELTeC texts as a curated benchmark or non-duplicated supplement. Do not include SWOW, MASC annotations, WordNet, or syntactic labels as if they were part of the 200 MB raw prose corpus.

**Implementation status:** not approved. The next research task is to settle the exact association record format, compare the candidate discovery/retrieval methods, test data-source rights and quality on a small source sample, and define the language-generation benchmark. Only after those decisions should corpus assembly begin.

**The success criterion is not that AAI connects every word to everything. It is that it discovers a broad, diverse network of reliable relationships, preserves their context and evidence, retrieves useful indirect connections, and uses learned language structures to communicate those relationships clearly.**

## 14. Adjacent prior art: never-ending language learning

Association AI should compare itself with **Never-Ending Language Learning (NELL)** [R115]. NELL continuously extracts structured beliefs from text and accumulates a growing knowledge base, using an ontology, seed examples, and iterative learning processes. This makes it a relevant prior-art system for persistent extraction and knowledge accumulation.

NELL is not identical to the proposed Association AI. It focuses on extracting typed entities and relations into a predefined ontology from web text, while Rebirth's Association research also asks how to discover contextual word/concept associations, distinguish word senses, learn sequence and grammatical patterns, and retrieve indirect associations. That difference is a research distinction, not evidence of novelty. Association AI must compare its data representation, relation induction, evidence management, and incremental learning against NELL and other knowledge-base construction systems before claiming a new approach.
