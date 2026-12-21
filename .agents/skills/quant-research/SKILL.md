---
name: quant-research
description: Use for a quantitative model comparison, simulation or backtest that needs a frozen design, reproducible implementation and independent review. Not for live trading or one-off market lookups.
---

# Quant research protocol

Keep these four artifacts together per run:

- `spec.md`: brief, hypothesis, equations, baseline, data provenance and
  availability, evaluation split/metric, uncertainty, seeds, and known limitations.
- Code, tests, and `results.csv` (or equivalent): exact run command, dependency
  versions and machine-readable metrics. Keep holdout inputs out of fitting/tuning.
- `review.md`: commands run, independent check, evidence, blockers and verdict.
- `paper.md`: question, method, main result, uncertainty, limitations and a
  reproduction command. Prefer a small labeled table; distinguish measured
  variance from volatility, and Monte Carlo uncertainty from market uncertainty.

For time-series/backtests, document timestamps and revisions, use chronological
splits, and test that altering future inputs doesn't change earlier decisions.
Treat strategy or parameter selection as fitting. Describe transaction costs,
trade timing, and constraints, or explain why they do not apply. If applicable,
report sensitivity and selection risk. With synthetic data, label the data
generator and say what the experiment cannot establish about markets.

Use local or synthetic inputs by default. If live data is necessary and authorized,
use one read-only source, record source/as-of time and field definitions, and state
what data is unavailable. Do not add a connector, API key, or external transfer
silently. A missing input is not evidence that a check passed.
