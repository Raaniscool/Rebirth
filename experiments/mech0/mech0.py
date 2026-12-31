#!/usr/bin/env python3
"""MECH-0: a small, dependency-free experiment in mechanism hypothesis testing.

This is a research harness, not a general AI. It compares active and passive
query selection over an explicit, deliberately limited hypothesis language.
The hidden environment is generated separately from the learner's hypotheses.
"""
from __future__ import annotations

import argparse
import json
import math
import random
import statistics
import time
from dataclasses import dataclass
from typing import Iterable, Optional


@dataclass(frozen=True)
class Switch:
    name: str
    left: int
    right: int
    closed: bool


@dataclass(frozen=True)
class Case:
    # Integer node IDs are deliberately anonymous. Node 0 is the battery.
    node_count: int
    wires: tuple[tuple[int, int], ...]
    switches: tuple[Switch, ...]
    target: int
    target_type: str
    target_color: str

    def key(self) -> str:
        payload = {
            "n": self.node_count,
            "w": sorted(tuple(sorted(e)) for e in self.wires),
            "s": sorted((s.name, min(s.left, s.right), max(s.left, s.right), s.closed)
                        for s in self.switches),
            "t": self.target,
            "type": self.target_type,
            "color": self.target_color,
        }
        return json.dumps(payload, sort_keys=True, separators=(",", ":"))


@dataclass(frozen=True)
class Hypothesis:
    # A synthesized latent predicate P0(node), reported as "powered" for clarity.
    max_depth: Optional[int]       # 1, 2, 3, or None (= recursive/unbounded)
    switch_policy: str             # none, closed, open, or any
    color_policy: str              # any, amber, or blue

    def complexity(self) -> tuple[int, int, int]:
        depth_cost = 4 if self.max_depth is None else self.max_depth
        switch_cost = {"none": 0, "closed": 1, "open": 1, "any": 2}[self.switch_policy]
        color_cost = 0 if self.color_policy == "any" else 1
        return (depth_cost, switch_cost, color_cost)

    def description(self) -> str:
        depth = "recursive path" if self.max_depth is None else f"path up to {self.max_depth} links"
        switches = {
            "none": "wires only",
            "closed": "wires + closed switches",
            "open": "wires + open switches",
            "any": "wires + switches in either state",
        }[self.switch_policy]
        color = "any target color" if self.color_policy == "any" else f"target color={self.color_policy}"
        return f"P0(x): {depth}; {switches}; {color}"


TRUE_RULE = Hypothesis(max_depth=None, switch_policy="closed", color_policy="any")


def candidate_programs() -> tuple[Hypothesis, ...]:
    # This is an explicit inductive bias. The experiment can only test search
    # within this grammar; it cannot establish open-ended invention.
    return tuple(
        Hypothesis(depth, switch_policy, color_policy)
        for depth in (1, 2, 3, None)
        for switch_policy in ("none", "closed", "open", "any")
        for color_policy in ("any", "amber", "blue")
    )


def _adjacency(case: Case, switch_policy: str) -> dict[int, set[int]]:
    graph = {i: set() for i in range(case.node_count)}

    def add(a: int, b: int) -> None:
        graph[a].add(b)
        graph[b].add(a)

    for a, b in case.wires:
        add(a, b)
    for sw in case.switches:
        allowed = (
            switch_policy == "any"
            or (switch_policy == "closed" and sw.closed)
            or (switch_policy == "open" and not sw.closed)
        )
        if allowed:
            add(sw.left, sw.right)
    return graph


def predicts(hyp: Hypothesis, case: Case) -> bool:
    if hyp.color_policy != "any" and case.target_color != hyp.color_policy:
        return False
    graph = _adjacency(case, hyp.switch_policy)
    frontier = {0}
    seen = {0}
    depth = 0
    while frontier:
        if case.target in frontier:
            return True
        if hyp.max_depth is not None and depth >= hyp.max_depth:
            return False
        next_frontier: set[int] = set()
        for node in frontier:
            next_frontier.update(graph[node] - seen)
        seen.update(next_frontier)
        frontier = next_frontier
        depth += 1
    return False


def oracle(case: Case, rule: Hypothesis = TRUE_RULE) -> bool:
    """Ground-truth environment, implemented independently of candidate scoring."""
    # The world follows the hidden rule: normal wires conduct; switch links
    # conduct according to the hidden switch policy; a target is activated if
    # the source can reach it within the hidden path-depth limit.
    if rule.color_policy != "any" and case.target_color != rule.color_policy:
        return False
    neighbors = [[] for _ in range(case.node_count)]
    for left, right in case.wires:
        neighbors[left].append(right)
        neighbors[right].append(left)
    for switch in case.switches:
        conducts = (
            rule.switch_policy == "any"
            or (rule.switch_policy == "closed" and switch.closed)
            or (rule.switch_policy == "open" and not switch.closed)
        )
        if conducts:
            neighbors[switch.left].append(switch.right)
            neighbors[switch.right].append(switch.left)
    frontier = [(0, 0)]
    seen = {0}
    while frontier:
        node, depth = frontier.pop(0)
        if node == case.target:
            return True
        if rule.max_depth is not None and depth >= rule.max_depth:
            continue
        for neighbor in neighbors[node]:
            if neighbor not in seen:
                seen.add(neighbor)
                frontier.append((neighbor, depth + 1))
    return False


def make_chain(length: int, *, switch_at: Optional[int] = None,
               switch_closed: bool = True, target_type: str = "lamp",
               color: str = "amber", broken_at: Optional[int] = None) -> Case:
    # length is number of links between battery (0) and target (length).
    wires: list[tuple[int, int]] = []
    switches: list[Switch] = []
    for i in range(length):
        if i == broken_at:
            continue
        if i == switch_at:
            switches.append(Switch(f"s{i}", i, i + 1, switch_closed))
        else:
            wires.append((i, i + 1))
    return Case(length + 1, tuple(wires), tuple(switches), length, target_type, color)


def make_query_pool(seed: int, size: int = 220) -> list[Case]:
    """Development/query distribution: small graphs and paths of 1-5 links."""
    rng = random.Random(seed)
    cases: dict[str, Case] = {}
    # Designed discriminators include direct links, bounded paths, broken
    # links, and open/closed switches. The locked test uses larger graphs.
    for length in range(1, 6):
        for color in ("amber", "blue"):
            for switch_at in (None, max(0, length // 2)):
                for closed in (False, True):
                    c = make_chain(length, switch_at=switch_at,
                                   switch_closed=closed, target_type="lamp",
                                   color=color)
                    cases[c.key()] = c
            if length >= 2:
                c = make_chain(length, target_type="lamp", color=color,
                               broken_at=length // 2)
                cases[c.key()] = c
    # Random small graphs, still lamp-only during concept induction.
    while len(cases) < size:
        n = rng.randint(4, 10)
        edges: list[tuple[int, int]] = []
        switches: list[Switch] = []
        for a in range(n):
            for b in range(a + 1, n):
                if rng.random() < 0.20:
                    if rng.random() < 0.35:
                        switches.append(Switch(f"s{a}_{b}", a, b, rng.choice((True, False))))
                    else:
                        edges.append((a, b))
        target = rng.randrange(1, n)
        c = Case(n, tuple(edges), tuple(switches), target, "lamp",
                 rng.choice(("amber", "blue")))
        cases[c.key()] = c
    return list(cases.values())


def make_initial_examples() -> list[tuple[Case, bool]]:
    # Deliberately confounded starter examples: amber targets happen to be
    # positive and blue targets negative. A robust learner must test color.
    examples = [
        make_chain(1, target_type="lamp", color="amber"),
        make_chain(2, switch_at=0, switch_closed=True,
                   target_type="lamp", color="amber"),
        make_chain(2, broken_at=0, target_type="lamp", color="blue"),
        make_chain(1, switch_at=0, switch_closed=False,
                   target_type="lamp", color="blue"),
    ]
    return [(case, oracle(case)) for case in examples]


class VersionSpaceLearner:
    def __init__(self) -> None:
        self.remaining = list(candidate_programs())
        self.examples: list[tuple[Case, bool]] = []

    def observe(self, case: Case, label: bool) -> None:
        self.examples.append((case, label))
        self.remaining = [h for h in self.remaining if predicts(h, case) == label]
        if not self.remaining:
            raise RuntimeError("No candidate remains: hidden rule is outside the declared grammar.")

    def chosen(self) -> Hypothesis:
        # Minimum description length tie-break. This tie-break is declared in
        # advance; the locked test split does not participate in it.
        return min(self.remaining, key=lambda h: (h.complexity(), h.description()))

    def disagreement(self, case: Case) -> float:
        if len(self.remaining) < 2:
            return 0.0
        positives = sum(predicts(h, case) for h in self.remaining)
        p = positives / len(self.remaining)
        if p in (0.0, 1.0):
            return 0.0
        return -(p * math.log2(p) + (1 - p) * math.log2(1 - p))


def active_query(learner: VersionSpaceLearner, pool: list[Case], used: set[str]) -> Case:
    available = [c for c in pool if c.key() not in used]
    if not available:
        raise RuntimeError("Query pool exhausted")
    # Highest disagreement, then prefer simpler/shorter deterministic keys.
    return max(available, key=lambda c: (learner.disagreement(c), -len(c.wires) - len(c.switches), c.key()))


def evaluate(hyp: Hypothesis, cases: Iterable[Case]) -> float:
    cases = list(cases)
    if not cases:
        return 0.0
    return sum(predicts(hyp, c) == oracle(c) for c in cases) / len(cases)


def make_locked_test(seed: int, n: int = 96) -> list[Case]:
    """Locked OOD test: longer paths and larger graphs, never query candidates."""
    rng = random.Random(seed)
    cases: dict[str, Case] = {}

    def relabel_chain(length: int, *, broken_at: Optional[int],
                      switch_at: Optional[int], switch_closed: bool,
                      target_type: str, color: str) -> Case:
        # Keep battery at 0, but randomly permute all relay nodes and target.
        ids = list(range(1, length + 1))
        rng.shuffle(ids)
        target = ids[-1]
        wires: list[tuple[int, int]] = []
        switches: list[Switch] = []
        for i in range(length):
            if i == broken_at:
                continue
            a, b = (0 if i == 0 else ids[i - 1]), ids[i]
            if i == switch_at:
                switches.append(Switch(f"heldout_s{i}", a, b, switch_closed))
            else:
                wires.append((a, b))
        return Case(length + 1, tuple(wires), tuple(switches), target,
                    target_type, color)

    # Longer chains (6-8 links) with near-misses and switch counterfactuals.
    for length in (6, 7, 8):
        for target_type in ("lamp", "door"):
            for color in ("amber", "blue"):
                variants = [
                    (None, None, True),                 # all wires: positive
                    (None, length // 2, True),           # closed switch: positive
                    (None, length // 2, False),          # open switch: negative
                    (length // 2, None, True),           # broken wire: negative
                ]
                for broken, switch_at, closed in variants:
                    c = relabel_chain(length, broken_at=broken,
                                      switch_at=switch_at, switch_closed=closed,
                                      target_type=target_type, color=color)
                    cases[c.key()] = c

    # Larger sparse worlds: add exactly equal positive and negative cases.
    def random_large_world(connected: bool, index: int) -> Case:
        length = rng.randint(6, 10)
        node_count = rng.randint(12, 16)
        relay_ids = list(range(1, node_count))
        rng.shuffle(relay_ids)
        path = [0] + relay_ids[:length]
        target = path[-1]
        wires: list[tuple[int, int]] = []
        switches: list[Switch] = []
        cut = None if connected else rng.randrange(length)
        for i, (a, b) in enumerate(zip(path, path[1:])):
            if i == cut:
                switches.append(Switch(f"cut_{index}_{i}", a, b, False))
            elif rng.random() < 0.25:
                switches.append(Switch(f"sw_{index}_{i}", a, b, True))
            else:
                wires.append((a, b))
        # Add small distractor components away from the target path.
        off_path = [x for x in range(node_count) if x not in path]
        for a, b in zip(off_path[::2], off_path[1::2]):
            if rng.random() < 0.5:
                wires.append((a, b))
        return Case(node_count, tuple(wires), tuple(switches), target,
                    rng.choice(("lamp", "door")), rng.choice(("amber", "blue")))

    for i in range(24):
        for connected in (True, False):
            c = random_large_world(connected, i)
            cases[c.key()] = c
    return list(cases.values())


def run_trial(seed: int, query_budget: int = 12) -> dict:
    pool = make_query_pool(seed + 10_000)
    test = make_locked_test(seed + 90_000)
    initial = make_initial_examples()
    forbidden_keys = {c.key() for c, _ in initial}
    if forbidden_keys.intersection(c.key() for c in test):
        raise RuntimeError("Initial examples leaked into the locked test split")
    if {c.key() for c in pool}.intersection(c.key() for c in test):
        raise RuntimeError("Query pool leaked into the locked test split")

    # Same initial evidence, candidate language, update rule, and query budget.
    active = VersionSpaceLearner()
    passive = VersionSpaceLearner()
    lookup: dict[str, bool] = {}
    for case, label in initial:
        active.observe(case, label)
        passive.observe(case, label)
        lookup[case.key()] = label

    active_used = {c.key() for c, _ in initial}
    passive_used = set(active_used)
    rng = random.Random(seed)
    active_history = []
    passive_history = []

    for step in range(query_budget):
        ca = active_query(active, pool, active_used)
        ya = oracle(ca)
        active.observe(ca, ya)
        active_used.add(ca.key())
        active_history.append({"step": step + 1, "remaining": len(active.remaining),
                               "test_accuracy": evaluate(active.chosen(), test),
                               "query": {"wires": len(ca.wires), "switches": [(s.closed) for s in ca.switches],
                                         "target_color": ca.target_color, "label": ya}})

        cp = rng.choice([c for c in pool if c.key() not in passive_used])
        yp = oracle(cp)
        passive.observe(cp, yp)
        passive_used.add(cp.key())
        passive_history.append({"step": step + 1, "remaining": len(passive.remaining),
                                "test_accuracy": evaluate(passive.chosen(), test),
                                "query": {"wires": len(cp.wires), "switches": [(s.closed) for s in cp.switches],
                                          "target_color": cp.target_color, "label": yp}})

    active_model = active.chosen()
    passive_model = passive.chosen()
    lookup_acc = sum(lookup.get(c.key(), False) == oracle(c) for c in test) / len(test)

    # Transfer test: train on lamps, then apply the same learned latent rule to
    # doors. The current grammar is target-type agnostic by construction.
    door_test = [c for c in test if c.target_type == "door"]
    active_transfer = evaluate(active_model, door_test)
    passive_transfer = evaluate(passive_model, door_test)
    return {
        "seed": seed,
        "query_budget": query_budget,
        "active_accuracy": evaluate(active_model, test),
        "passive_accuracy": evaluate(passive_model, test),
        "lookup_accuracy": lookup_acc,
        "active_transfer_accuracy": active_transfer,
        "passive_transfer_accuracy": passive_transfer,
        "locked_test_cases": len(test),
        "locked_door_cases": len(door_test),
        "active_remaining_hypotheses": len(active.remaining),
        "passive_remaining_hypotheses": len(passive.remaining),
        "active_hypothesis": active_model.description(),
        "passive_hypothesis": passive_model.description(),
        "active_history": active_history,
        "passive_history": passive_history,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seeds", type=int, default=30, help="number of independent query-order seeds")
    parser.add_argument("--queries", type=int, default=12, help="additional oracle queries per learner")
    parser.add_argument("--json", action="store_true", help="print full trial results as JSON")
    args = parser.parse_args()
    if args.seeds < 1 or args.queries < 1:
        parser.error("--seeds and --queries must be positive")

    start = time.perf_counter()
    trials = [run_trial(seed, args.queries) for seed in range(args.seeds)]
    elapsed = time.perf_counter() - start
    fields = ("active_accuracy", "passive_accuracy", "lookup_accuracy",
              "active_transfer_accuracy", "passive_transfer_accuracy")
    summary = {
        field: {
            "mean": statistics.mean(t[field] for t in trials),
            "stdev": statistics.stdev(t[field] for t in trials) if len(trials) > 1 else 0.0,
        } for field in fields
    }
    print("MECH-0 pilot: bounded hypothesis selection, not open-ended concept invention")
    print(f"Seeds: {args.seeds} | Additional queries per learner: {args.queries} | Runtime: {elapsed:.3f}s")
    for field, stats in summary.items():
        print(f"{field:28s} mean={stats['mean']:.3f}  stdev={stats['stdev']:.3f}")
    print("\nFirst trial models:")
    print(" active :", trials[0]["active_hypothesis"])
    print(" passive:", trials[0]["passive_hypothesis"])
    print("\nInterpretation: active/passive differences are query-selection effects only;")
    print("the hypothesis grammar already contains a recursive-connectivity option.")
    print("locked tests use 6-10 link paths and larger graphs; query cases use paths up to 5 links.")
    if args.json:
        print(json.dumps({"summary": summary, "trials": trials}, indent=2))


if __name__ == "__main__":
    main()
