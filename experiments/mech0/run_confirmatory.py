#!/usr/bin/env python3
"""Reproduce the preregistered MECH-0 confirmation: 100 seeds, 3 queries."""
from __future__ import annotations

import csv
import json
import statistics
from pathlib import Path

from mech0 import TRUE_RULE, run_trial

SEEDS = range(1000, 1100)
QUERY_BUDGET = 3


def exact_rule(trial: dict, learner: str) -> bool:
    return trial[f"{learner}_hypothesis"] == TRUE_RULE.description()


def main() -> None:
    trials = [run_trial(seed, QUERY_BUDGET) for seed in SEEDS]
    fields = (
        "active_accuracy",
        "passive_accuracy",
        "active_transfer_accuracy",
        "passive_transfer_accuracy",
    )
    summary = {
        name: {
            "mean": statistics.mean(trial[name] for trial in trials),
            "stdev": statistics.stdev(trial[name] for trial in trials),
        }
        for name in fields
    }
    summary.update(
        {
            "active_exact_count": sum(exact_rule(t, "active") for t in trials),
            "passive_exact_count": sum(exact_rule(t, "passive") for t in trials),
            "active_minus_passive": statistics.mean(
                t["active_accuracy"] - t["passive_accuracy"] for t in trials
            ),
            "seed_start": 1000,
            "seed_end": 1099,
            "query_budget": QUERY_BUDGET,
        }
    )
    Path("confirmatory_summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )
    with Path("confirmatory_per_seed.csv").open(
        "w", newline="", encoding="utf-8"
    ) as stream:
        writer = csv.writer(stream)
        writer.writerow(
            (
                "seed",
                "active_accuracy",
                "passive_accuracy",
                "active_exact_rule",
                "passive_exact_rule",
                "active_door_accuracy",
                "passive_door_accuracy",
            )
        )
        for trial in trials:
            writer.writerow(
                (
                    trial["seed"],
                    trial["active_accuracy"],
                    trial["passive_accuracy"],
                    exact_rule(trial, "active"),
                    exact_rule(trial, "passive"),
                    trial["active_transfer_accuracy"],
                    trial["passive_transfer_accuracy"],
                )
            )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
