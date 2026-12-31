# 01 — Research Field Map\n\n**Historical note:** this field map records the first Rebirth ideas (including RAE/CTE/TPE) before the project was reorganized into four AI research tracks. Use documents 14–20 and the current roadmap for present design decisions.

## Executive summary

There is no single accepted boundary around "non-neural AI." A system may use symbols, rules, logic programs, search, graphs, cellular automata, evolutionary change, causal models, or distributed vector representations without being a conventional neural network.

Several early Rebirth ideas have close relatives:
- RAE overlaps with production systems, adaptive rule systems, artificial chemistries, and evolutionary program synthesis.
- CTE overlaps with event-based representations, causal graphs, model-based reasoning, and causal discovery.
- TPE overlaps with goal management, agenda-based problem solving, blackboard architectures, and conflict resolution.
- Morphogenic Intelligence overlaps with morphogenetic computation, membrane systems, and self-assembling systems.
- Possibility Intelligence overlaps with hypothesis spaces, search, planning, and model-based counterfactual reasoning.
- Symbiotic Intelligence overlaps with multi-agent systems, stigmergy, and distributed problem solving.

These overlaps do not make the ideas useless. They tell us what has already been attempted and where a genuinely different mechanism would need to appear.

## 1. Symbolic AI and production systems

**Basic idea:** represent knowledge explicitly as symbols, relations, facts, and procedures. A production system commonly has working memory, condition-action rules, and a mechanism that matches rules against the current state and selects which to apply.

SOAR and ACT-R are major cognitive architectures. They differ in assumptions about memory, learning, and problem solving. Modern architectures may also contain numeric activation or utility mechanisms, so "symbolic" does not necessarily mean "no numbers."

**Strengths:** explicit, inspectable knowledge; rule traces can explain which procedure supported a conclusion; learning can add or change structures rather than weights.

**Limitations:** rules may be expensive to author or discover; rule sets can grow and conflict; recognition and action selection can become bottlenecks; hand-authored primitives may limit what can be learned.

**Rebirth implication:** RAE should not simply be a renamed if-then rule engine. It needs a credible mechanism for inventing, composing, testing, revising, and deleting procedures from experience.

Sources: [R01], [R02], [R03], [R04].

## 2. Cognitive architectures

A cognitive architecture is an organization for capabilities such as perception, working memory, long-term memory, goals, action selection, learning, and problem solving.

A 2018 survey classifies architectures by symbolic, emergent, and hybrid knowledge-processing patterns. A larger historical review discusses dozens of architectures. Designing memory, goals, attention, and decisions as interacting parts is therefore not itself new.

**Questions for Rebirth:**
- Can the system create or reorganize its own functional components?
- Can it invent representations instead of only filling predefined memory slots?
- Can it learn its own control strategy?
- Can it transfer a procedure between domains without a manually authored mapping?

Sources: [R01], [R03], [R04].

## 3. Inductive logic programming and program synthesis

**Basic idea:** infer symbolic rules or programs from examples, often using background knowledge and search through candidate explanations.

Inductive logic programming (ILP) learns logical relations rather than requiring every example to be represented as a dense numeric vector. It can learn rules that generalize beyond examples, including recursive programs and invented predicates.

Program synthesis is broader: constructing programs from specifications, examples, constraints, or other guidance. Genetic programming is a related method that evolves whole candidate programs.

**Why it matters:** these areas offer concrete routes toward a system that changes its procedures rather than only adjusting numeric parameters.

**Limitations:** search spaces can become enormous; results depend on available primitives and language bias; a program that fits examples may fail on unseen cases; evaluation can be expensive.

**Rebirth implication:** investigate a program library whose members can be composed, tested, simplified, and generalized. The key question is how a system invents useful primitives and controls search costs.

Sources: [R05], [R06], [R07].

## 4. Evolutionary computation and genetic programming

**Basic idea:** maintain candidate solutions, evaluate them, and use variation and selection to produce new candidates. Genetic programming is notable because the evolving objects can be programs rather than fixed-length parameter vectors.

This is a possible source of inspiration for self-modifying computational structures. A candidate system could evolve procedures, graph structures, rule sets, or small interpreters.

**Important distinction:** an evolutionary algorithm does not automatically produce an intelligent agent. It optimizes candidates against an evaluation procedure. A narrow evaluation can produce narrow behavior.

**Limitations to test:** evaluation cost, loss of useful structures, premature convergence, and failure to generalize. Open-ended growth is not guaranteed.

**Rebirth implication:** compare evolution with incremental learning from individual experiences. Whole-population evolution may be too expensive for small local hardware.

Sources: [R06], [R07].

## 5. Causal discovery and model-based reasoning

**Basic idea:** represent variables and relationships, then infer candidate causal structures from observations and, when possible, interventions. A causal model aims to represent how changes propagate through a system, not merely which events correlate.

Causal discovery includes constraint-based, score-based, and functional-model approaches. Observational data alone often cannot uniquely identify a causal graph; interventions and assumptions can help distinguish explanations.

**Why it matters for CTE:** an event history can be used to form hypotheses about what caused what. Merely storing events in chronological order does not produce causal understanding.

**Important caution:** if two events happen together, that does not prove one caused the other. Hidden variables and alternative causal graphs may explain the same observations.

**Rebirth implication:** CTE needs a hypothesis system that records evidence, uncertainty, alternative explanations, and what experiment would distinguish them.

Sources: [R08], [R09], [R10].

## 6. Artificial chemistry and morphogenetic computation

**Artificial chemistry:** a computational framework often described by a set of possible molecules, interaction rules, and an algorithm specifying how interactions occur. Complex structures or behaviors may emerge from local reactions.

**Morphogenetic systems:** computational models inspired by growth, shape formation, self-assembly, homeostasis, and self-repair. Some models use membranes, compartments, local interactions, and geometry.

**Why it matters:** these approaches explore computation where organization can emerge or change rather than being a fixed collection of modules.

**Limitations:** emergent patterns may be complex but not useful; growth can consume unbounded memory or processing time; local rules do not automatically provide goals, semantics, or general reasoning; computational universality does not imply easy learning.

**Rebirth implication:** Morphogenic Intelligence could be explored as structural growth, but its components need measurable roles, resource limits, and learning signals. Pattern complexity alone is not evidence of intelligence.

Sources: [R11], [R12], [R13].

## 7. Cellular automata and local-rule computation

A cellular automaton consists of discrete cells whose states update according to local rules. Simple local rules can generate complex patterns; some cellular automata are computationally universal.

**Why it matters:** this is a strong example of complex computation emerging from repeated local interactions without conventional neural layers.

**Limitations:** interesting dynamics do not automatically encode useful knowledge; computation may be difficult to control or interpret; local rules need an adaptation mechanism if the system is expected to learn.

**Rebirth implication:** use cellular-automaton-like local interaction as an experimental substrate, not as a claim that a grid of cells is inherently intelligent.

Sources: [R14], [R15].

## 8. Stigmergy and distributed coordination

**Basic idea:** an action leaves a trace in a shared environment, and that trace influences later actions by the same or other agents. Agents can coordinate indirectly through environmental changes rather than direct messages.

Examples studied include social insects, robotics, and online collaboration.

**Why it matters for Symbiotic Intelligence:** multiple specialized processes could contribute to a common workspace. A useful discovery can leave a trace that attracts further work; stale or unhelpful traces can fade.

**Limitations:** traces can become noisy, stale, or self-reinforcing; coordination may be slow; shared memory can become a bottleneck; indirect coordination does not guarantee understanding.

**Rebirth implication:** test whether a shared evolving workspace can coordinate independent problem solvers without a single central controller.

Sources: [R16], [R17], [R18].

## 9. Hyperdimensional computing and vector-symbolic architectures

HDC/VSA represents information using high-dimensional vectors and operations such as binding, bundling, and permutation. It can represent structured associations and perform certain computations efficiently.

**Important classification:** HDC is often described as neuro-inspired, but it is not the same as a conventional multilayer neural network trained by backpropagation. It still relies on vector representations, so it may or may not fit Rebirth's strictest interpretation of "not following neural networks at all."

**Rebirth implication:** keep HDC as an optional comparison or representation technique, not a default foundation.

Sources: [R19], [R20].

## 10. Memory as experience, not just a fact database

Research on cognitive architectures distinguishes memory functions such as encoding experience, retaining it, retrieving it, and using retrieved episodes. Recent work continues to investigate how episodes are represented and integrated with higher-level cognition.

**Rebirth implication:** a useful memory system may need separate forms:
- Raw or compact event records.
- Generalized knowledge extracted across events.
- Procedural memory for learned actions.
- Temporary working state for current reasoning.
- Confidence, provenance, and links to contradictory evidence.

A key design problem is deciding what to preserve, what to compress, and when repeated experience should change a general belief.

Sources: [R21], [R22], [R23].

## Main conclusions

1. Non-neural learning is a real research space. Rebirth does not need to invent the idea of learning without backpropagation.
2. The most promising opportunity is structural learning: learnable programs, rule systems, causal models, and self-organizing structures offer ingredients for systems that change how they compute.
3. Memory and reasoning must be connected. A stored event becomes useful when the system can retrieve it, compare it with other events, and use it to make or test a prediction.
4. Emergence needs evaluation. Complexity, self-organization, and self-modification are not equivalent to intelligence.
5. A blank system is not literally blank. It still needs a computational substrate, primitive operations, an environment, feedback, and constraints. The research question is how much higher-level organization it can discover for itself.
