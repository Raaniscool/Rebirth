# 14 — Structural Learning Deep Dive: Candidate Learning Architectures

**Research session:** 04  
**Status:** Historical candidate comparison. Its early ACML preference is provisional and is superseded by the cross-track challenge in document 18 and MECH-0 in documents 19–20. No full implementation is approved.  
**Question:** How should Structural Learning AI discover reusable mechanisms from experience, test whether they are correct, revise them, and build more powerful concepts from them?

## 1. Executive conclusion

The current evidence supports three serious candidate approaches:

1. **Trace-to-Library Learner (TLL):** records execution experiences, finds repeated structures, and turns them into reusable procedures.
2. **Active Counterexample-Guided Mechanism Learner (ACML):** proposes explicit rules for how actions change situations, selects experiments that distinguish competing rules, and revises its rules when predictions fail.
3. **Relational Predicate-Invention Learner (RPIL):** learns logical relationships and invents reusable predicates or higher-order abstractions that express repeated relational mechanisms.

The strongest current candidate for Rebirth is **ACML**, with a carefully limited path to add library abstraction after it has learned mechanisms that pass independent tests. TLL is the lowest-risk way to study reusable procedures, but it does not independently solve mechanism discovery. RPIL may be better for domains that require rich relationships between multiple objects, but its search space and dependence on a predefined logic language are substantial risks.

This is a research recommendation, not a final design decision. The next step is to challenge ACML against the alternatives with a controlled benchmark design.

## 2. Define exactly what Structural Learning is trying to learn

The word "mechanism" needs a precise meaning. For the first experiment, define it as an **explicit, executable description of a repeatable state transition under stated conditions**.

A simple experience has the form:

- observed state before an action;
- action and its arguments;
- observed state after the action;
- context and other relevant conditions.

The difference between the two states is the observed effect. A candidate mechanism attempts to explain which preconditions and relationships predict that effect.

A mechanism candidate can be represented as:

- **Preconditions:** facts that must be true before the action;
- **Action pattern:** the action and the variables it acts on;
- **Effects:** facts added, removed, or changed;
- **Context guards:** additional conditions that limit when the rule applies;
- **Exceptions:** known contexts where the candidate does not apply;
- **Evidence:** supporting and contradicting episode identifiers;
- **Status:** proposed, tested, reliable within a scope, revised, or rejected.

Illustrative example:

- If switch S is powered and connected to lamp L,
- and the action is toggle(S),
- then the on/off state of L changes.

The agent should not be given this rule. It must infer a candidate from observations and experiments.

This representation is deliberately narrow. It does not yet describe all possible knowledge or intelligence. It gives us a falsifiable first target: discover reusable explanations of state changes and use them in unfamiliar situations.

### Prediction is not automatically causation

If a switch and lamp often change together, that correlation alone does not establish that the switch controls the lamp. A useful trainer must allow controlled interventions: try the switch while holding other relevant conditions fixed, or compare cases where the connection or power condition differs.

For this first symbolic environment, the trainer can define the true transition rules and measure whether interventions distinguish them. The system should claim only that it discovered a predictive mechanism within the tested environment. Broader causal claims require stronger assumptions and evidence.

## 3. What existing research tells us

### 3.1 Program synthesis: learning programs from specifications

Program synthesis searches for an executable program that satisfies a specification. A specification can consist of examples, constraints, demonstrations, execution traces, or other descriptions of intended behavior.

A major lesson from the synthesis literature is that the learner needs a **search language or syntactic bias**. If it may generate any imaginable program, the search space is far too large. The language makes the search tractable but also limits what can be discovered. Other central issues include how examples guide the search, how candidates are checked, and how efficiently the system explores alternatives. See [R71].

For Rebirth, this means our first Structural Learning AI will inevitably have some human-designed primitives and representation. The research challenge is to make those foundations small and extensible, and to test how much useful structure the system can invent itself.

### 3.2 Learning from execution traces

Kuat Yessenov's MIT dissertation studies synthesizing programs from execution traces and demonstrations. It uses a database of full execution traces and matches shorter demonstrations against them to infer code snippets, including missing setup steps. It demonstrates that traces can be rich learning evidence, but its task is constrained to code synthesis in application frameworks, not general discovery of mechanisms in arbitrary environments. See [R72].

Yogananda Jeppu's Oxford dissertation studies learning symbolic system abstractions from execution traces using SAT and program synthesis. The method infers finite-state automata and synthesizes transition predicates to consolidate information from traces. It also studies evaluating abstraction completeness using equivalence checking and simulation relations. This is relevant to learning a compact model of system behavior from observed transitions. See [R73].

**What we can borrow:** episodes, temporal order, repeated transition patterns, symbolic predicates, and ways to check whether a learned abstraction captures observed system behavior.

**What we cannot assume:** that repeated traces alone reveal the underlying mechanism, or that an abstraction accurate on observed traces will generalize to unobserved contexts.

### 3.3 Counterexample-guided inductive synthesis

CEGIS uses an iterative loop:

1. Generate a candidate program consistent with the examples currently known.
2. Check whether it satisfies a specification or test.
3. If it fails, obtain a counterexample.
4. Add the counterexample to the evidence and generate a refined candidate.

The original CEGIS family and extensions show how synthesis and verification can cooperate. Some variants use theory solvers to reason about constants or symbolic constraints. See [R61].

A counterexample is especially useful when it reveals exactly which part of a proposed mechanism is wrong. For example, if a candidate says "whenever A is on, B turns on after action X," a counterexample where A is on but B does not change may reveal a missing connection or power condition.

However, CEGIS is not a magic generalization guarantee. Its effectiveness depends on the candidate language, the quality of the specification, and the checker. A candidate that passes a finite random test set may still fail on unseen cases. Formal correctness claims are only possible under the relevant formal assumptions and verification setup.

### 3.4 Active automata learning

Dana Angluin's L* algorithm learns regular languages by asking membership queries and equivalence queries, where a teacher can return a counterexample when the current conjecture is wrong. Under the stated teacher model and finite-state assumptions, the algorithm has formal learning guarantees. See [R74].

This gives us a strong idea for Structural Learning: do not only wait for random experiences. Select questions or experiments that help distinguish competing hypotheses.

But L* is specialized to finite-state language models and depends on particular query access. It does not directly solve arbitrary program learning, relational mechanism discovery, or reusable procedure invention. We should use it as a specialized baseline for state-machine environments and as inspiration for active experiment selection, not assume it is the whole architecture.

### 3.5 Relational rule learning and predicate invention

Inductive logic programming (ILP) learns logical relations or programs from examples and background knowledge. Meta-interpretive learning can use a set of higher-order templates, sometimes called metarules, to guide the construction of candidate clauses. Cropper and Muggleton show how higher-order abstractions and predicate invention can reduce the size and sample complexity of learned programs in their tested domains. See [R05] and [R75].

This is useful when a mechanism involves relationships among several objects and should generalize across different object names. For example, a learned rule should apply to any powered switch connected to any lamp, not just a particular switch called S1 and lamp called L1.

The limitation is that the learner still depends on a chosen predicate vocabulary, a set of allowed rule forms, and a search strategy. Predicate invention can be expensive, and a poorly chosen background language can prevent the system from expressing the right mechanism.

### 3.6 Library learning is a later but important step

Stitch learns reusable abstractions from a corpus of programs in a domain-specific language. It searches for common structure that can be packaged into library functions. This is highly relevant once Structural Learning can already generate or infer programs. But a system that compresses a set of programs is not necessarily the system that discovered those programs from experience. See [R24] and [R35].

This distinction matters for Rebirth:
- **Mechanism discovery** explains observed changes and predicts new ones.
- **Library learning** finds repeated structure across already available mechanisms or procedures.
- **Procedure composition** uses learned building blocks to solve larger tasks.

They may work together, but they should be evaluated separately.

## 4. Candidate architecture A — Trace-to-Library Learner (TLL)

### Core idea

TLL begins with a stream of state-action-state experiences or demonstrations. It looks for recurring action and transition patterns, abstracts the repeated parts into parameterized procedures, and retains procedures that help solve new tasks.

### Internal structure

1. **Episode store:** ordered observations, actions, outcomes, and context.
2. **Trace segmenter:** identifies meaningful sub-sequences or transition chunks.
3. **Pattern aligner:** compares episodes with different object names or state details.
4. **Abstraction proposer:** replaces repeated concrete details with variables and produces a reusable procedure.
5. **Replay evaluator:** runs the candidate procedure against stored and held-out experiences.
6. **Procedure library:** stores accepted abstractions, their source episodes, and known scope.

### Learning cycle

- Collect demonstrations or the agent's own successful task executions.
- Segment them into candidate sub-procedures.
- Align similar sequences.
- Propose parameterized abstractions.
- Replay them on supporting and held-out examples.
- Reject or revise abstractions that fail.
- Reuse accepted abstractions in later tasks.

### Strengths

- Closely connected to demonstrated library-learning research.
- Easy to inspect: one can see the original traces and the extracted procedure.
- Can reduce repeated computation and support hierarchical composition.
- Does not require the learner to solve the entire mechanism-discovery problem immediately.
- A useful first experiment for measuring abstraction quality and transfer.

### Weaknesses

- It may learn what successful agents did without learning why the actions worked.
- Similar traces can come from different underlying mechanisms.
- It may overvalue frequent patterns and miss rare but important concepts.
- If it only sees successful demonstrations, it may learn brittle sequences that fail when context changes.
- It needs a source of traces. It does not by itself solve how the system explores and discovers them.

### Trainer requirements

A custom task environment is helpful but not necessarily a sophisticated interactive trainer for the first version. A trace collector can record demonstrations or agent executions in a common environment.

The trainer must:
- generate many tasks with repeated structure and changed object identities;
- capture complete state/action/outcome traces;
- hold out new combinations of familiar sub-procedures;
- test whether a proposed abstraction transfers rather than merely replaying a memorized sequence.

**Assessment:** best as a procedure-abstraction module or a low-risk baseline. Not sufficient by itself for Rebirth's goal of discovering mechanisms through experience.

## 5. Candidate architecture B — Active Counterexample-Guided Mechanism Learner (ACML)

### Core idea

ACML attempts to learn explicit rules describing how actions change the world. It does not only observe examples. It proposes hypotheses, predicts outcomes, selects informative experiments, tests predictions, and revises its rules when they fail.

This is the strongest match to the current Structural Learning research hypothesis.

### Internal structure

1. **Episode memory:** stores state, action, state change, context, and provenance.
2. **State abstraction:** represents objects, properties, and relationships as typed symbolic facts.
3. **Candidate generator:** constructs possible preconditions, action patterns, and effects from the observed data.
4. **Hypothesis manager:** tracks competing mechanisms and their supporting or contradicting episodes.
5. **Experiment selector:** chooses an action or test that makes competing candidates predict different outcomes.
6. **Environment interface:** performs the chosen experiment and receives the resulting observation.
7. **Counterexample reviser:** changes the candidate by adding a missing condition, splitting contexts, changing an effect, or rejecting the rule.
8. **Mechanism library:** retains mechanisms that pass independent validation and allows later composition.

### Example learning sequence

Suppose the system sees:
- a switch is active;
- it toggles the switch;
- a lamp turns on.

It first proposes a broad candidate: toggling an active switch turns on a lamp.

The trainer generates a situation with an active but disconnected switch. The agent predicts that the lamp will turn on. It does not. That counterexample shows the candidate is too broad.

The agent proposes a revised rule involving a connection. A second experiment tests a connected but unpowered switch. If the lamp still does not change, the learner may add a power precondition.

Only after the candidate predicts a variety of independent cases should it be accepted within that tested domain. These examples are illustrative; the actual environment's rules must remain hidden from the agent.

### Learning cycle

1. Observe an episode and encode its state transition.
2. Generate candidate explanations using the allowed representation.
3. Eliminate candidates inconsistent with observed episodes.
4. Identify where surviving candidates disagree.
5. Select an experiment that distinguishes those candidates.
6. Perform the experiment in the environment.
7. Add the result as evidence or counterexample.
8. Revise, split, generalize, or reject mechanisms.
9. Validate on independent generated cases.
10. Compose mechanisms into larger procedures only after their individual behavior is reliable.
11. Preserve provenance and revision history.

### How experiment selection can work

The agent can maintain a finite set of candidate hypotheses. It searches for an input state and action for which the candidates predict different results.

If candidates disagree on whether the lamp changes when power is removed, then testing that condition is more informative than repeating a case on which all candidates agree.

For an early deterministic prototype, the selection strategy can be simple:
- prefer experiments that split the remaining candidates into different prediction groups;
- avoid repeating tests whose outcomes are already known;
- account for experiment cost;
- preserve alternatives when evidence does not distinguish them.

We do not need a neural policy to choose experiments. The first version can use explicit prediction comparison and bounded search. Later research can compare information-gain or other query-selection strategies.

### Strengths

- Directly targets explanatory, reusable transition mechanisms.
- Uses failures as structured information rather than only as negative reward.
- Active experiments can distinguish causal conditions from incidental correlations in a controlled world.
- Supports context-specific mechanisms and explicit exceptions.
- Provides clear evidence trails: which episodes support a rule, and which counterexamples caused revisions.
- Can be tested using a custom symbolic environment with exact hidden rules.

### Weaknesses

- Candidate generation depends on a carefully designed rule language.
- Search can grow rapidly as the number of predicates, variables, and conditions increases.
- Active experiments may be expensive or may fail to distinguish hypotheses if the environment offers limited control.
- A bad trainer or incomplete observation model can cause false conclusions.
- Context splitting can overfit: a learner may add a special case for every failure rather than discover the underlying general rule.
- A mechanism that predicts state changes in a toy world may not transfer to rich, noisy environments.

### Trainer requirements

**A custom symbolic interactive trainer is strongly recommended.**

It should generate hidden rule systems and let the agent choose actions and experiments. The trainer knows the actual rules so it can generate controlled scenarios and evaluate candidate predictions, but it must never reveal the hidden rules directly.

**Assessment:** strongest candidate for the core learning loop. It still needs a defined search language, disciplined experiment budgets, and tests showing that it learns more efficiently than passive rule fitting or memorization.

## 6. Candidate architecture C — Relational Predicate-Invention Learner (RPIL)

### Core idea

RPIL represents experience as logical facts and tries to learn general rules over entities and their relationships. It can invent new predicates that summarize repeated combinations of lower-level relationships.

Instead of memorizing that switch S1 activates lamp L1, it may learn a rule that applies to any switch and lamp satisfying the relevant relationships.

### Internal structure

1. **Typed fact store:** represents entities, properties, actions, and relations.
2. **Background vocabulary:** provides a small set of primitive predicates and allowed operations.
3. **Rule templates:** constrain the shape of candidate logical clauses.
4. **Hypothesis search:** builds rule candidates that explain positive and negative examples.
5. **Predicate inventor:** introduces reusable concepts when repeated relational structures appear.
6. **Rule evaluator:** tests candidates against examples and held-out scenarios.
7. **Rule library:** stores invented predicates and their definitions.

### Learning cycle

- Convert experiences into logical facts and positive/negative examples.
- Search for rules consistent with the evidence and allowed templates.
- Introduce a predicate when it compresses a repeated relational structure.
- Test the rule on examples with different entity identities and arrangements.
- Revise or reject it when it fails.
- Compose invented predicates into larger relational programs.

### Strengths

- Natural representation for multi-object relationships.
- Variables allow rules to generalize across object names.
- Can represent recursive and compositional rules.
- Predicate invention provides a direct route to reusable conceptual vocabulary.
- ILP has decades of research, established baselines, and interpretable hypotheses.

### Weaknesses

- The result depends heavily on the predicate language and rule templates supplied by the designer.
- Search over variables, clauses, recursion, and invented predicates can become expensive.
- It may need carefully structured positive and negative examples.
- Without active interaction it can struggle to know which additional experience would distinguish competing rules.
- A logical rule that fits a dataset may still be causally wrong if the examples are observational and confounded.

### Trainer requirements

A custom environment is not always required for offline ILP, because it can learn from labelled relational examples. However, for Rebirth's desired experience-driven behavior, the same interactive symbolic world used by ACML is valuable. It can generate relational examples and allow the agent to request interventions.

**Assessment:** strong alternative if relational generalization and predicate invention become central. It may be too representation-heavy for the first experiment, but should be included as a serious baseline or later candidate.

## 7. Specialized approach: active automata learning

Active automata learning should be included as a specialized comparison, not treated as the whole Structural Learning architecture.

It is well suited to learning finite-state behavior when the system can ask queries and receive counterexamples. A generated switch laboratory with a small, finite state space can include a subset where a correct finite-state learner is possible.

Its limitations are important:
- finite-state representations may be unable to express parameterized relational mechanisms compactly;
- exact learning guarantees depend on the teacher and query assumptions;
- learning an automaton is not the same as discovering a reusable library of mechanisms.

It gives us a valuable benchmark: if our first mechanism learner cannot beat a specialized finite-state learner on a finite-state task, we may be adding unnecessary complexity.

## 8. Close prior art: relational action-model learning

Structural Learning's current MECH-0 design is close to **relational action-model learning**. Rodrigues, Gérard, and Rouveirol's active relational action-model learner (IRALe) incrementally learns relational action models and uses active exploration to obtain counterexamples that can force model revision [R111]. A 2026 preprint studies conditional and quantified action effects with uncertainty-guided exploration [R113]. These methods overlap directly with our proposed state/action/effect rules, experiment selection, and counterexample revision.

This overlap changes our originality claim. We must not claim that active relational rule learning or counterexample-driven action-model revision is new. The more specific Rebirth question is whether the system can discover compact latent predicates or abstractions from experience and reuse them across tasks, while learning when that transfer is valid. Even this is not assumed novel: predicate invention, relational ILP, and library learning are established adjacent fields [R05], [R75], [R24], and [R25].

MECH-0 does not implement IRALe or OHCAM as baselines. It is currently only a controlled active-versus-random comparison inside a small fixed grammar. Implemented action-model learners must be added before any comparative originality or performance claim.

### Recursion is a hypothesis, not a free capability

The current MECH-0 grammar contains a recursive/unbounded path candidate. The learner is choosing among supplied alternatives; it is not inventing the recursive operator. The next discriminating experiment must run matched versions with (a) finite-depth hypotheses only and (b) an explicitly recursive representation. If the recursive version succeeds only because it was handed the right operator, report that as representation bias rather than autonomous invention.

## 9. Side-by-side comparison

| Criterion | TLL | ACML | RPIL |
|---|---|---|---|
| Main input | Execution traces and demonstrations | State-action-outcome episodes and experiments | Relational facts and examples |
| Main learned object | Reusable procedure | Conditional transition mechanism | Logical rule and invented predicate |
| Learns why a transition occurs? | Not reliably | Explicit target | Potentially, with interventions |
| Active experimentation | Optional | Central | Optional extension |
| Object/relationship generalization | Through pattern alignment | Through variables and typed conditions | Native strength |
| Counterexample revision | Replay and modify abstraction | Core operation | Fits naturally into rule search |
| Procedure composition | Strong | Planned after rule validation | Strong through composition/recursion |
| Main bottleneck | Trace quality and alignment | Search and experiment selection | Predicate and clause search |
| Trainer need | Trace-producing task environment | Custom interactive symbolic environment | Relational data generator; interactive environment recommended |
| Best first role | Baseline and later library module | Main candidate | Alternative learner/baseline |

## 10. Recommended direction for Rebirth

The present recommendation is to continue researching **ACML as the primary candidate**, not to approve it for implementation just yet.

A plausible later architecture would combine three capabilities in a strict order:

1. **Mechanism induction:** infer explicit precondition-action-effect rules from episodes.
2. **Active testing:** choose experiments that separate competing rule hypotheses and use counterexamples to revise them.
3. **Library abstraction:** after mechanisms are validated, identify recurring structures and convert them into reusable higher-level procedures.

RPIL-style predicate invention should be tested as an alternative representation for relational tasks. TLL and Stitch-style abstraction should be tested as a separate library-learning stage, not confused with the mechanism-discovery loop.

This avoids starting with a giant hybrid that has no clear explanation for which part causes improvement.

### Candidate representation to investigate further

A first candidate rule format could use:
- typed entities and variables;
- unary properties and binary/multi-argument relationships;
- action predicates;
- precondition clauses;
- add/delete or state-change effects;
- context guards;
- evidence and counterexample identifiers;
- explicit links to mechanisms that use or compose this rule.

The initial language should be expressive enough for conditional and relational rules, but small enough that candidate generation is measurable. Recursion, unbounded loops, new primitive operations, and arbitrary code execution should be deferred until we have evidence that the smaller language is insufficient.

## 10. Proposed trainer specification

### Decision

**Custom trainer required:** a deterministic symbolic mechanism laboratory plus a shared experiment logger and evaluator.

This is not necessarily a separate training framework or dashboard. The unique part is the controlled environment and task generator. A common Rebirth harness can handle experiment records, seeds, metrics, and reports.

### Environment

The trainer generates a hidden world containing:
- typed objects;
- visible and hidden properties;
- relationships among objects;
- a set of available actions;
- deterministic state-transition rules for the first version;
- optional context conditions and exceptions.

The agent receives observations and can choose actions. After each action, it observes the resulting state and can compare it with its prediction.

Begin with full observability of the ordinary state and hidden transition rules. Do not add partial observability and noise until the basic rule-learning mechanism works. Otherwise, it will be difficult to distinguish a learning failure from an observation failure.

### Curriculum

**Level 0 — Basic transformations:** identify simple state changes after actions.

**Level 1 — Conditional mechanisms:** discover that an action only works when a condition is satisfied.

**Level 2 — Relational mechanisms:** generalize across objects by discovering relationships such as connected-to, contains, or powered-by.

**Level 3 — Discriminating experiments:** distinguish competing explanations using controlled interventions.

**Level 4 — Exceptions and context:** discover when a rule needs a guard, when it should split into two rules, and when a counterexample disproves it.

**Level 5 — Composition:** combine independently learned mechanisms into procedures for unseen tasks.

**Level 6 — Changing rules:** detect when a world changes and revise mechanisms without discarding unrelated useful knowledge.

Do not unlock every level at once. The task generator should make each capability measurable separately.

### Example world family

A small switch laboratory could include switches, lamps, power sources, wires, doors, locks, pressure plates, and containers. The trainer chooses hidden relationships and conditions. The agent can inspect the visible state and perform allowed actions.

The same world family can test:
- whether it notices a condition;
- whether it tests the condition rather than assuming correlation;
- whether it generalizes from one object identity to another;
- whether it learns a reusable mechanism;
- whether it combines mechanisms to complete a new goal.

The object names and story are not the intelligence test. The hidden structure and generalization requirements are.

### Information the trainer may and may not provide

The trainer may provide:
- normal observations;
- the outcome of the action taken;
- a task goal;
- a resource or experiment budget;
- a counterexample consisting of a real observed case where the learner's prediction failed.

The trainer must not provide:
- hidden rule definitions;
- correct preconditions;
- the intended predicate invention;
- an answer key during training;
- direct hints that reveal which candidate rule is correct.

The evaluator may inspect hidden rules to grade predictions and generate counterexamples, but its internal state must remain separate from the agent.

### Reproducibility

Each generated world should record:
- random seed;
- hidden rule set identifier;
- object and relationship configuration;
- training/validation/test assignment;
- interaction and experiment budgets;
- agent version and configuration;
- every observation, action, prediction, and outcome.

The evaluator should use held-out mechanisms and combinations, not merely new random seeds of the same memorized examples.

## 11. Baselines and ablation tests

A serious trainer must compare ACML with alternatives.

### Baselines

- **Lookup memorizer:** stores exact observed state-action-outcome cases.
- **Fixed hand-written rules:** provides a strong manually designed reference for the environment.
- **Search-only synthesizer:** searches for a solution but does not retain knowledge across tasks.
- **Passive rule learner:** receives examples but cannot choose experiments.
- **Trace-only learner:** extracts procedures from observed traces without learning conditional mechanisms.
- **ILP/MIL learner:** learns relational rules from examples using a defined logic language.
- **Finite-state learner:** specialized automata learner on the finite-state subset.

### Ablations

Run the ACML candidate with one capability removed at a time:
- no active experiment selection;
- no counterexample-driven revision;
- no relational variables;
- no explicit evidence and provenance;
- no context splitting;
- no reusable mechanism library;
- no composition.

This helps determine which parts actually improve performance.

### Measurements

| Metric | What it tests |
|---|---|
| Held-out transition accuracy | Does the mechanism predict unseen state changes? |
| Goal success | Does the learned mechanism help solve tasks? |
| Object transfer | Does it work with new entities and arrangements? |
| Experiment efficiency | How many tests are needed to identify useful rules? |
| Counterexample recovery | Can it correct a mistaken rule? |
| False mechanism rate | How often does it retain unsupported rules? |
| Context generalization | Does it learn the right conditions rather than memorize cases? |
| Composition success | Can it combine known rules in new ways? |
| Continual retention | Does new learning damage older capabilities? |
| Library compression | Does abstraction reduce repeated procedure length? |
| Runtime and memory | Can candidate search and memory scale? |
| Interpretability | Can each decision be traced to rules and evidence? |

Do not collapse these into one score. High task success with poor false-rule control can be misleading, and a compact library can be useless if it fails held-out tasks.

## 12. Failure criteria and design changes

The candidate should be revised or abandoned if:
- it performs no better than lookup memorization on held-out combinations;
- active experiments do not reduce the number of interactions needed to distinguish rules;
- it creates a separate rule for every training example;
- rule revisions repeatedly break previously validated mechanisms;
- its candidate language cannot express simple target mechanisms without major hand-coded additions;
- search cost grows too quickly on small increases in objects or predicates;
- it cannot beat a specialized finite-state baseline on a finite-state task;
- it only succeeds when the trainer reveals hidden information or provides carefully selected examples.

If trace abstraction alone achieves the same transfer with much lower cost, prefer the simpler method. If ILP performs better on relational tasks, consider RPIL as the core for those domains. The project should follow measured results rather than loyalty to the first idea.

## 13. What is still open after this session

This deep dive narrows the design space but does not settle:
1. the exact symbolic DSL and its primitive operations;
2. how candidate conditions and effects are generated efficiently;
3. how actions are selected when several hypotheses remain;
4. when to generalize, split, reject, or preserve uncertain mechanisms;
5. how a reliable procedure library is built without over-compressing;
6. how the learner handles non-deterministic or partially observable worlds;
7. whether the same mechanism representation transfers to non-symbolic domains.

These questions need follow-up research and later controlled experiments.

## 14. Research decision

**Current leading candidate:** Active Counterexample-Guided Mechanism Learner (ACML).

**Trainer decision:** Build a custom deterministic symbolic environment if and when the candidate reaches implementation approval. Use a shared benchmark and logging harness; do not build a large standalone trainer framework yet.

**Recommended next research:** define and compare candidate mechanism languages and search algorithms. In particular, investigate enumerative search, constraint-based synthesis, inductive logic programming, and methods for controlling candidate-space growth. Then attempt to disprove ACML using the strongest feasible trace, ILP, and finite-state baselines.

**No implementation is approved yet.** This session provides a more precise candidate and test plan, not proof that the architecture is novel or intelligent.\n\nThe proposed next experiment is now specified in [21-cross-domain-concept-reuse.md](21-cross-domain-concept-reuse.md). It asks whether Rebirth can invent a latent predicate, reuse it across domains with different primitive vocabulary, and avoid overgeneralizing when a target domain adds a separate condition. This experiment must be compared against TRAMP-style transfer and existing predicate-invention/library-learning methods.\n