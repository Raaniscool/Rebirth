# 08 — Architecture Discovery AI

**Rebirth AI 3**
**Research status:** exploratory candidate comparison. Session 06 compares full-agent programs, typed component graphs, and generative architecture grammars, with multiple outer search strategies. Document 18 supersedes the early typed-graph/quality-diversity preference: no representation or search method is selected. No implementation is approved.
**Core question:** Can an AI discover better computational architectures and learning procedures instead of only learning inside an architecture designed by humans?

**Current decision:** no candidate representation or search method selected. Compare executable agent programs, typed component graphs, and generative architecture grammars; begin with simple bounded search before considering evolutionary or quality-diversity methods. See [16-architecture-discovery-deep-dive.md](16-architecture-discovery-deep-dive.md) and [18-cross-architecture-design-challenge.md](18-cross-architecture-design-challenge.md).

A central requirement is that each candidate must include its own learning process. Search must assess the candidate before and after receiving experience, not simply reward a static program that already solves the training tasks.

## 1. What this AI is

The Architecture Discovery AI should search for complete ways of computing.

Its output is not simply an answer to a task, nor just a reusable concept. Its output is a candidate system blueprint: a set of components, memory structures, update rules, selection procedures, and control flow that together define an agent.

This separates it from Structural Learning AI:
- Structural Learning AI learns reusable task concepts and procedures inside a chosen framework.
- Architecture Discovery AI changes the framework that determines how processing, memory, and learning are organized.

The discoverer itself will still have a fixed outer search engine at first. The experimental question is how much of the candidate inner architecture it can invent.

## 2. What prior research already demonstrates

### AutoML-Zero

Real et al. (ICML 2020) introduced a system that searches for complete machine-learning algorithms using basic mathematical operations as building blocks, reducing dependence on expert-designed layers. Evolutionary search recovered known algorithms and discovered useful algorithmic components.

Important Rebirth caveat: the work's reported discoveries include neural networks trained by backpropagation. It demonstrates that algorithmic procedures can be searched from simple primitives, but it is not evidence that a non-neural general intelligence has been discovered.

What we can learn:
- define a low-level instruction language;
- represent candidate algorithms as executable programs;
- use evolutionary search over program structures;
- evaluate candidates on actual tasks;
- use strict limits and validation to control search.

### Meta-learning curiosity algorithms

Alet et al. (ICLR 2020) formulated the generation of curiosity strategies as a meta-learning problem. An outer process searched over code-like programs, while an inner agent learned in task environments. The researchers reported generating 52,000 candidate exploration algorithms and identified two approaches that performed competitively with or better than human-designed methods across several simulated domains.

Important Rebirth caveat: their program language included neural-network modules as well as other building blocks. The paper is evidence for searching over algorithmic strategies, but the full search space is not compatible with our strict non-neural design rule.

### Quality-diversity and novelty search

Quality-diversity methods preserve multiple high-quality solutions with different behaviors rather than keeping only one winner. Novelty search can encourage behavior diversity, while quality-diversity methods combine diversity with performance.

This is useful for Rebirth because architecture search can converge too early on one design. Maintaining a range of distinct candidate architectures may reveal useful approaches that a single fitness ranking would discard.

Novelty is not the same as usefulness. Candidate diversity must be paired with measurable task performance, reliability, and resource cost.

### Research references
See [R32] through [R35] for automated algorithm discovery and meta-learning curiosity. The deeper comparison of program representations, evolutionary search, quality-diversity, adaptive evaluation, and recent full-algorithm synthesis is documented in [16-architecture-discovery-deep-dive.md](16-architecture-discovery-deep-dive.md), with references [R81] through [R92].

## 3. What Rebirth should make different

The central hypothesis is:

**A search system using a small, non-neural language of computational primitives can discover complete agent architectures that outperform hand-designed alternatives on held-out tasks under matched resource budgets.**

This is an ambitious hypothesis. Architecture search is expensive, and the search space is shaped by the primitives chosen by the researchers.

We should not claim the AI invented computation from nothing. We provide the instruction language, evaluator, task environment, and resource limits. The AI searches for new arrangements and update procedures within that space.

## 4. Proposed internal design

### A. Architecture description language

Each candidate blueprint describes:
- state representation;
- memory organization;
- input-processing operations;
- reasoning or search procedure;
- action selection;
- learning/update rule;
- control and scheduling;
- resource limits;
- optional mechanisms for creating or revising components.

The language should support symbolic records, graphs, executable procedures, event stores, queues, local-state systems, and bounded search. It should not include neural layers, learned connection weights, gradient optimizers, or neural policies.

### B. Candidate generation

Generate candidate architectures through typed program operations:
- add, remove, or replace a component;
- change a data representation;
- alter how components connect;
- change scheduling or control flow;
- introduce a new subprocedure;
- modify a learning or memory update rule;
- compose two existing mechanisms.

Every candidate must pass static validation before it can run.

### C. Evaluation loop

1. Generate candidate blueprint.
2. Validate syntax, types, and resource limits.
3. Run on a small training task set.
4. Measure task success, generalization, and resource use.
5. Test promising candidates on a separate validation set.
6. Preserve candidates that add useful performance or diversity.
7. Mutate or recombine selected candidates.
8. Evaluate final candidates on held-out tasks that were not used to guide search.

Do not use the final test set during search.

### D. Multi-objective selection

Do not reduce everything to one score too early. Track a candidate's:
- task performance;
- held-out transfer;
- learning speed;
- memory use;
- compute cost;
- robustness;
- interpretability;
- behavioral or structural novelty.

A Pareto-style archive can preserve candidates that are strong in different dimensions. A novelty archive can preserve structurally or behaviorally distinct candidates, but novelty must not replace performance.

### E. Safety and reproducibility of the search process

Candidate architectures should run in a restricted virtual machine or sandbox with:
- bounded instructions and memory;
- deterministic seeds where possible;
- no unrestricted file, network, or operating-system access;
- execution timeouts;
- complete experiment logs;
- versioned candidate descriptions;
- the ability to replay and compare results.

This keeps generated programs inspectable and prevents the search process from corrupting the experiment environment.

## 5. First prototype

**Prototype name:** AD-0

**Task:** discover small agents for a family of simple deterministic environments, such as sequence transformations or grid navigation.

Begin with a tiny set of non-neural primitives:
- read and write a symbolic state;
- compare, select, and transform values;
- store and retrieve records;
- create a subprocedure;
- execute bounded search;
- update a rule from a counterexample;
- schedule a process;
- choose an action.

The AI must be able to change the arrangement and update logic of these mechanisms, not merely tune constants.

Compare:
1. a hand-designed agent;
2. random candidate generation;
3. evolutionary search without diversity preservation;
4. evolutionary or program search with a quality-diversity archive;
5. a search over the same primitives but with the architecture frozen and only parameters adjustable.

Use equal evaluation budgets. The most promising candidates should be rerun across multiple seeds and on held-out task variations.

## 6. Measurements

- best held-out task performance;
- number of candidate blueprints evaluated;
- valid-candidate rate;
- search cost per useful candidate;
- performance versus compute budget;
- architecture diversity;
- robustness across random seeds;
- transfer to new task families;
- how often discovered components are reused;
- interpretability and reproducibility of candidate blueprints;
- sensitivity to the primitive vocabulary.

## 7. Main failure modes

- **Search-space bias:** useful architectures are impossible to express in our language.
- **Evaluator overfitting:** candidates exploit quirks of training tasks.
- **Search cost:** most compute is wasted evaluating poor candidates.
- **Premature convergence:** all candidates become variations of one design.
- **Complexity reward hacking:** the system grows larger without becoming better.
- **Brittle blueprints:** candidates perform well only on one seed or environment.
- **Hidden neural dependency:** a supposedly non-neural candidate relies on a neural component in its generator or execution path.
- **Uninterpretable discoveries:** the system finds candidates we cannot reliably reproduce or analyze.

## 8. Open research questions

1. What is the smallest useful language for expressing complete agents?
2. How can the system discover memory structures and update rules jointly?
3. Can it learn which experiments most efficiently distinguish candidate architectures?
4. Can it retain diverse candidates without wasting most of its compute?
5. Can one discovered architecture transfer across task families?
6. Can the system improve its own search procedure without introducing neural components?
7. Can it identify and explain why one architecture works better than another?
8. How can we prevent the evaluator from becoming the actual source of intelligence?

## 9. Current assessment

This AI is conceptually the closest to inventing new ways of thinking, but it will probably be the most expensive to train because every candidate architecture must be evaluated.

AutoML-Zero and meta-learning curiosity research show that algorithm discovery through search is possible in constrained settings. They do not prove that general intelligence or a broadly useful non-neural architecture can be automatically discovered.

**Research status update:** see [16-architecture-discovery-deep-dive.md](16-architecture-discovery-deep-dive.md). Typed component graphs are the leading candidate representation; bounded evolutionary search with a quality-diversity archive is the leading search hypothesis. A custom architecture evaluation trainer is required. No implementation is approved. Further research must specify the graph schema, type system, allowed program primitives, and protections against evaluation leakage.
