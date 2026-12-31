# 06 — Structural Learning AI

**Rebirth AI 1**
**Research status:** candidate design grounded in symbolic program learning and library-learning research. Its early emphasis on procedure-library abstraction is only one hypothesis; document 18 and MECH-0 require active action-model learning, predicate invention, trace reuse, and specialist baselines to compete before a design is selected. No full implementation is approved.
**Core question:** Can a system turn individual experiences into reusable computational concepts that make future problems easier to solve?

## 1. What this AI is

The Structural Learning AI should learn a growing language of its own.

It begins with a small set of primitive operations. When solving tasks, it constructs procedures from those primitives. It then searches across successful procedures for repeated structures and turns useful repeated patterns into new named operations.

The key learning target is not a collection of memorized answers. It is a reusable library of concepts and procedures that can be composed to solve new problems.

Example:
- Primitive operations: inspect a list, compare two values, select an item, append an item.
- Experience: solve several sorting and filtering tasks.
- Discovery: the system notices that a repeated sequence performs a common filtering operation.
- Abstraction: it creates a reusable procedure for that pattern.
- Transfer: later tasks can call the new procedure rather than rediscovering the whole sequence.

This is a concrete, testable form of structural learning.

## 2. What prior research already demonstrates

### Program synthesis and library learning

Program synthesis constructs programs from examples, constraints, or specifications. Library learning goes further: it discovers reusable functions that compress and simplify many programs.

**Stitch (Bowers et al., POPL 2023)** is especially relevant. It builds functional abstractions from a corpus of programs in a domain-specific language, using a corpus-guided top-down search. Its paper reports that Stitch was 3–4 orders of magnitude faster and used 2 orders of magnitude less memory than the compared deductive library-learning approach, while achieving comparable or better library quality on the paper's evaluation. These are results for those experiments, not a universal speed guarantee.

Why this matters for Rebirth:
- It shows that abstraction discovery can be formulated as a search over program structure.
- It provides a concrete non-neural codebase and baseline.
- It points to program compression as one measurable signal of reusable structure.

Stitch is not a general intelligence system. It receives programs in a defined language and learns abstractions over that corpus. Rebirth would need to add experience collection, choosing what to learn, testing transfer, and continual revision.

### DreamCoder (Ellis et al.)

DreamCoder also learns a library of symbolic abstractions while solving tasks. It alternates between solving tasks and compressing or refactoring discovered programs into new abstractions.

Important Rebirth caveat: DreamCoder uses a neural search policy as part of its system. Its symbolic library-learning ideas are relevant, but the full system does not meet Rebirth's strict no-neural-core requirement. We should study its abstraction mechanism without importing its neural search controller.

### Inductive logic programming

ILP learns logical relationships and rules from examples and background knowledge. It is a direct non-neural precedent for learning explicit reusable knowledge. Its limits include search complexity and dependence on the chosen predicate language and background knowledge.

### Research references
See [R05] and [R06] for ILP, [R24] for Stitch, and [R25] for DreamCoder in the bibliography.

## 3. What Rebirth should make different

A Rebirth version should not merely copy an existing library-learning system. The research opportunity is a persistent learner that:
1. learns procedures from new experiences;
2. discovers recurring substructures;
3. creates abstractions only when they improve reuse or transfer;
4. tests abstractions on new tasks rather than only the examples that inspired them;
5. revises or retires abstractions after counterexamples;
6. tracks provenance so every learned concept can be inspected;
7. controls library growth and search cost.

The central hypothesis is:

**A bounded, continually revised library of executable concepts can improve compositional generalization and reduce future search cost without neural-network weights.**

That is a hypothesis to test, not a result.

## 4. Proposed internal design

### A. Primitive vocabulary

Begin with a deliberately small typed set of operations. Example types:
- integers and booleans;
- sequences and sets;
- records and named fields;
- grids and coordinates;
- equality, comparison, selection, transformation, and composition;
- conditional branching and bounded iteration.

Keep the vocabulary small enough that its bias is visible. If the primitive set already contains the answer to every task, the system is not discovering much.

### B. Procedure representation

Represent each procedure as an inspectable syntax tree or directed acyclic graph:
- input types;
- output type;
- operations;
- intermediate values;
- preconditions;
- expected resource cost;
- examples supporting it;
- counterexamples;
- version and parent procedures.

No opaque weight matrix is needed.

### C. Candidate construction

Generate candidate procedures by composing compatible primitives and existing abstractions. Use type checking, small-depth search, and equivalence checks to prune invalid or redundant candidates.

### D. Abstraction discovery

When multiple successful procedures contain a repeated substructure:
1. identify the shared expression;
2. propose a new parameterized operation;
3. rewrite the original procedures using the new operation;
4. verify that outputs remain equivalent on their recorded examples;
5. test the abstraction on held-out tasks;
6. keep it only when it improves a predeclared measure such as total description length, search effort, or transfer performance.

Repeated syntax alone is not proof of a real concept. The abstraction must be useful outside the examples that created it.

### E. Continual correction

Store evidence for and against each procedure. When a counterexample appears, the system can:
- narrow its preconditions;
- split an overly broad procedure into cases;
- replace a faulty subprocedure;
- mark the abstraction as unreliable;
- roll back to an earlier version.

Do not silently rewrite old knowledge without retaining history.

## 5. First prototype

**Prototype name:** SL-0

**Task family:** small symbolic sequence and grid transformations.

Training examples should teach basic transformations independently. Test tasks should combine familiar operations in combinations that were never shown during training.

Compare:
1. a lookup table that memorizes examples;
2. a fixed primitive library with no abstraction learning;
3. a program-search baseline that does not retain learned abstractions;
4. a structural learner with a persistent abstraction library;
5. Stitch as an external reference baseline where its input language and task setup can be matched fairly.

The first prototype should focus on one narrow domain. Do not start with open-ended text conversation.

## 6. Measurements

- task success on training and held-out examples;
- performance on unseen combinations of learned operations;
- number of examples required to learn an abstraction;
- search nodes or candidate programs evaluated;
- runtime and peak memory;
- library size and total description length;
- frequency of reuse of each abstraction;
- rate of false or harmful abstractions;
- retention after new learning;
- time required to recover from a counterexample.

A good result would show that learned abstractions make new tasks easier without simply memorizing the training set or growing the library without bound.

## 7. Main failure modes

- **Primitive bias:** the initial language quietly contains the solution.
- **Over-abstraction:** repeated syntax is compressed even when it has no reusable meaning.
- **Under-abstraction:** useful patterns are missed because they look different syntactically.
- **Search explosion:** candidate programs grow faster than pruning can control.
- **Brittle concepts:** a procedure works only on the examples that generated it.
- **Library bloat:** memory and lookup costs rise faster than task coverage.
- **Catastrophic edits:** new learning breaks older abstractions.

## 8. Open research questions

1. Can the system invent useful intermediate data types, not just functions?
2. Can it discover the same operation expressed in different ways?
3. Can it identify which abstraction should be split, generalized, or deleted?
4. Can it build hierarchical concepts without making search prohibitively expensive?
5. Can it learn from interaction and outcomes, not only pre-made input/output pairs?
6. Can it invent an effective representation for a domain it has not seen before?

## 9. Current assessment

This is the most immediately buildable of the three AIs because program synthesis and library-learning systems provide clear representations, baselines, and small test environments. It is not automatically the most intelligent or the most promising long-term approach.

**Research status update:** see [14-structural-learning-deep-dive.md](14-structural-learning-deep-dive.md) for the comparison of trace-based abstraction, active counterexample-guided mechanism induction, and relational predicate invention. ACML is the leading candidate, not an approved implementation. Continue researching its mechanism language and search strategy before building.
