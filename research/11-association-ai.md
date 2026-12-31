# 11 — Association AI: Learning Through Connections

**Status:** Historical research synthesis. Document 18 supersedes the earlier hybrid preference: Association AI must first establish a sparse count/PPMI baseline and add graph, context, activation, or generation components only when ablations justify them. This document does not claim semantic association is new or that language understanding has been demonstrated.

## 1. Research question

Can a system learn useful language and concept knowledge by discovering, organizing, testing, and recombining relationships between pieces of information?

The fourth Rebirth architecture is provisionally named **Association AI (AAI)**. Its central learning object is a growing collection of **contextual associations**: explicit relationships supported by evidence.

The initial thought experiment is to provide roughly 200 MB of English text and let the system discover connections from that corpus. It may initially produce broken English. The research question is whether its learned associations and language patterns can become increasingly useful through its own learning process.

## 2. What counts as an association?

An association is a recorded relationship between two or more representations. It must carry more information than a bare link.

A candidate record should include:
- source and target nodes;
- relation type;
- context or word sense;
- supporting and contradicting evidence;
- confidence or evidence strength, with a defined calculation;
- discovery method and provenance;
- links to related paths or higher-order patterns.

Illustrative examples:
- dog —is-a→ animal
- dog —can-make→ barking sound
- bark —has-sense→ tree outer covering
- tree —part-of-environment→ forest

The system should not confuse an indirect path with a direct fact. A path from dog to forest through several associations may be useful for exploration, but it does not prove that dogs are forest animals.

## 3. What existing research already covers

### 3.1 Distributional semantics

Distributional semantics studies how word meaning can be inferred from the contexts in which words occur. A common principle is that words appearing in similar contexts may have related meanings. Traditional models often represent words through context features and co-occurrence statistics. These are useful references, but a standard vector-space model is not automatically the architecture we want.

### 3.2 Semantic networks and lexical graphs

Semantic networks represent words, concepts, or senses as nodes and their relationships as edges. WordNet is a well-known lexical resource with relations among word senses. Research also studies how semantic networks are structured and how they grow.

Graphs can be inspectable and can represent multiple kinds of relationships. They can also become expensive: graph construction and some graph algorithms do not scale easily. A naive graph connecting every word to every other word would create huge amounts of noise and storage cost.

### 3.3 Co-occurrence is not enough

A simple co-occurrence graph connects words that appear near one another. The size of the context window matters: a wide window can add spurious links, while a narrow window can miss meaningful relationships.

Co-occurrence should be treated as evidence for a possible association, not proof of a semantic relation. The system needs different evidence channels, such as local context, sentence structure, recurring phrases, and broader document context.

### 3.4 Lexical resources and graph enrichment

Existing work combines distributional evidence with manually constructed lexical resources to enrich typed semantic graphs. Recent work also explores automated lexical graph construction using language models. Systems that depend on a pretrained LLM are useful comparisons, but they are not evidence that AAI itself can learn the same knowledge from raw text without one.

### 3.5 Associative creativity and multi-hop connections

Research on semantic association and divergent semantic integration explores how concepts can be connected through shared or indirect context. This is relevant to the idea that AAI should discover more than immediate word neighbors.

However, a surprising connection is not automatically a correct or useful connection. AAI must distinguish a creative hypothesis from a supported relationship.

## 4. Proposed architecture hypothesis

The first architecture to investigate is a **typed, context-sensitive associative memory**.

### 4.1 Node types

Potential node types include tokens, lemmas, word senses, phrases, concepts, events, grammatical roles, and recurring patterns. These types should be introduced only when experiments show they help. The initial prototype can use a smaller subset.

### 4.2 Relationship types

Candidate relation types include:
- appears-near, appears-before, appears-after;
- modifies, subject-of, object-of;
- is-a, part-of, used-for, has-property;
- similar-context-to, contrasts-with;
- participates-in-event, paraphrase-of.

Causal relations such as causes or prevents must not be inferred from mere co-occurrence. They require stronger evidence and a separate validation process.

### 4.3 Context and ambiguity

A word may have multiple senses. For example, bark can refer to a sound or the outer covering of a tree; bank can refer to a financial institution or a river edge.

The system must avoid merging every use into one undifferentiated node. One possible design is to connect an initial word node to candidate sense nodes, then attach evidence and relationships to the sense that best fits each context.

Sense separation should remain revisable. Early text may not provide enough evidence to distinguish two meanings reliably.

### 4.4 Evidence before confidence

Do not assign confidence merely because an edge has been seen many times. Repeated copied text, boilerplate, or one narrow context can inflate frequency.

Store independent evidence where possible, including the number of distinct contexts and documents, diversity of surrounding words, relation-pattern consistency, contradictory examples, and whether a relation was directly observed or inferred through a path.

A confidence score can be added later, once its interpretation and calibration are defined.

## 5. Candidate learning cycle

1. **Read:** tokenize the corpus and retain sentence and document boundaries.
2. **Discover units:** identify recurring words, phrases, and candidate senses.
3. **Extract evidence:** record local co-occurrence, order, phrase patterns, and syntactic relationships.
4. **Propose associations:** create typed candidate links from repeated patterns.
5. **Resolve context:** separate competing senses or keep the association explicitly ambiguous.
6. **Expand:** follow existing links to propose multi-hop or cross-context hypotheses.
7. **Check:** search for supporting and contradicting examples.
8. **Revise:** merge, split, weaken, reject, or retype associations when new evidence warrants it.
9. **Compress:** retain useful patterns and provenance while controlling memory growth.
10. **Generate:** use learned lexical, relational, and sequence knowledge to construct candidate utterances.
11. **Evaluate:** test whether the utterance preserves the intended relation and whether its structure is understandable.

This is a proposed cycle, not an established result. Each stage should be independently measurable and ablatable.

## 6. A crucial distinction: associations do not equal language

A network of word relationships alone will not teach grammar. To produce sentences, AAI also needs evidence about word order, phrase boundaries, agreement and inflection, grammatical roles, recurring sentence patterns, compositional meaning, and context-sensitive word choice.

Knowing that dog, bark, and loud are associated does not tell the system how to form a grammatical sentence about a dog barking loudly.

The first language generator should use explicit sequence and structure knowledge learned from the corpus. It should not silently rely on a conventional neural language model if the goal is to evaluate AAI's own learning mechanism.

## 7. The first experiment: AAI-0

Start with a small, inspectable corpus and a compact implementation before attempting the full 200 MB target.

### Stage A — corpus microscope
- Read plain text and preserve document and sentence boundaries.
- Count tokens, phrases, and recurring sequences.
- Extract simple local co-occurrence and word-order evidence.
- Display candidate associations with source contexts.
- Inspect false associations.

### Stage B — typed relation learner
- Add phrase and grammatical-pattern extraction.
- Propose typed relationships from repeated patterns.
- Store evidence and counterevidence.
- Separate likely word senses where context supports it.
- Evaluate relation quality on held-out text.

### Stage C — associative expansion
- Generate multi-hop hypotheses from existing links.
- Penalize paths that rely on weak or unrelated edges.
- Retrieve evidence for proposed connections.
- Preserve the path that produced each hypothesis.
- Compare expansion against a baseline that only uses direct co-occurrence.

### Stage D — language construction
- Learn frequent sentence and phrase structures.
- Select words using contextual associations.
- Fill grammatical roles using learned patterns.
- Track whether generated sentences express intended relationships.
- Evaluate on text not used during learning.

### Stage E — larger corpus

Only after the small prototype works should we scale toward the proposed 200 MB corpus. Measure parsing throughput, vocabulary size, node count, edge count, disk use, RAM, and query latency. Corpus size alone does not guarantee fluency or broad knowledge.

## 8. Evaluation plan

| Measurement | What it tests |
|---|---|
| Relation precision | How many proposed links are supported? |
| Relation recall | How many target relationships are discovered? |
| Relation typing | Does the system identify the kind of link correctly? |
| Sense separation | Does it keep different meanings from collapsing together? |
| Evidence traceability | Can each association be traced to source contexts? |
| Contradiction handling | Does it revise links when evidence conflicts? |
| Multi-hop path quality | Are indirect connections meaningful rather than arbitrary? |
| Held-out generalization | Does it discover useful links in unseen text? |
| Language structure | Does generated text follow learned sequence and grammar patterns? |
| Semantic coherence | Does generated text preserve relevant relationships? |
| Resource efficiency | What are the memory, runtime, and storage costs? |

### Baselines

- raw word co-occurrence graph;
- n-gram or Markov text generator;
- manually curated lexical network such as WordNet;
- typed relation extractor with no multi-hop expansion;
- associative learner with no contradiction handling;
- associative learner with no phrase or grammar learning;
- optionally, a neural language model as an external comparison, not as AAI's core.

Do not collapse all evaluation into one score. A system may have high relation recall but poor precision, or fluent output that is semantically empty.

## 9. Main risks and research questions

1. **Combinatorial growth:** how can the system search a large association space without constructing every possible edge?
2. **Noise:** how can it avoid turning incidental co-occurrence into false knowledge?
3. **Polysemy:** how should it discover and revise word senses?
4. **Evidence dependence:** how can it detect copied or highly correlated evidence?
5. **Association versus truth:** how can it avoid treating correlation as causation?
6. **Long-range relationships:** how can it discover useful links across sentences or documents?
7. **Compositional meaning:** how can it understand a phrase as more than a bag of associated words?
8. **Forgetting and compression:** which associations should be retained, merged, or discarded?
9. **Generation:** can the learned network support coherent language without a separate pretrained language model?
10. **Novelty:** which parts are established techniques, and what exact mechanism, if any, would be new?

## 10. How AAI differs from the other Rebirth systems

| AI | Primary thing it learns or develops |
|---|---|
| Structural Learning AI | Reusable mechanisms, rules, and executable procedures |
| Self-Organizing AI | Its own organization through local interactions |
| Architecture Discovery AI | New computational blueprints and learning systems |
| Association AI | Contextual relationships among words, concepts, events, and patterns |

The four systems should remain independently testable. Shared file formats or benchmark tools may be useful later, but they should not share a hidden learning engine by default.

## 11. Research conclusion

Association networks, distributional semantics, lexical graphs, and word-sense resources are established areas. The broad idea of connecting words and concepts is not new.

The promising research direction is to investigate a particular learning process: a system that discovers typed, context-sensitive associations from raw text, records their evidence, proposes indirect connections, checks counterevidence, and learns the sequence structures needed to use those associations in language.

The first milestone is modest and falsifiable:

**Given a small plain-text corpus, can AAI build an inspectable association network that discovers useful relationships on held-out text, handles at least a few ambiguous words, and generates simple sentences from patterns it learned itself?**

If it cannot pass that test, revise the architecture before scaling. If it can, expand the experiment and compare it with established baselines.

## 12. Research status update

The deeper architecture and corpus comparison is documented in [17-association-ai-deep-dive.md](17-association-ai-deep-dive.md). That report compares sparse distributional memory, typed associative graphs, spreading-activation retrieval, predictive language models, and a hybrid candidate. It also proposes a source-audited 200 MB human-authored prose corpus, with the written OANC subset as a contemporary anchor and individually verified Project Gutenberg works for historical breadth.

The current hybrid direction is a candidate, not an implementation approval. A corpus ingestion and evaluation pipeline is required; a separate dynamic simulator is not currently necessary. Human word-association norms and annotated lexical resources should remain separate evaluation assets, not be counted as raw prose in the 200 MB target.

## 13. Key references

See [05-references.md](05-references.md), entries R45–R54 and R93–R106, for the focused bibliography.
