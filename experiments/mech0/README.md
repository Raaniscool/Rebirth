# MECH-0

A small standard-library-only Python experiment comparing lookup, passive example selection, and active disagreement-based query selection in a hidden-rule switch world.

## Requirements

- Python 3.10 or newer
- No third-party packages

## Run

From this directory:

```bash
python mech0.py --seeds 30 --queries 12
python -m unittest -v
python run_confirmatory.py
```

On Windows, double-click `run_mech0.bat` for the quick run or `run_confirmatory.bat` for the frozen 100-seed confirmation. See `RUN_ON_WINDOWS.txt`.

The confirmatory script reproduces the 100 seeds (1000–1099) and 3-query budget specified in research document 19. It writes `confirmatory_summary.json` and `confirmatory_per_seed.csv`.

## Important limits

The learner selects among 48 predeclared hypotheses. The grammar already includes recursive reachability, so the experiment does not establish open-ended concept invention or autonomous invention of recursion. The hidden task and candidate language were built together; stronger baselines and fresh task generators remain necessary.

See [the experimental specification](../../research/19-mech0-experimental-spec.md) and [results](../../research/20-mech0-pilot-results.md).
