# Defensive TSMOM v33 — Frozen T1 Candidate

This repository isolates the most strongly supported candidate from the broader defensive TSMOM
research: three separately calibrated 63/126/252-session trend sleeves combined at equal weight.
Rejected v33 overlays and unrelated strategy versions are intentionally excluded.

## Historical evidence

| Period | Net CAGR | Net Sharpe | Max drawdown |
|---|---:|---:|---:|
| 2008–2016 train | 2.36% | 1.159 | -5.18% |
| 2017–2020 reused development | 5.31% | 1.076 | -7.33% |
| 2017–2020, doubled transaction cost | 5.29% | 1.073 | -7.33% |

The development period was repeatedly inspected during earlier research. These figures are not an
independent OOS result and do not prove future profitability. The candidate is frozen under
`T1_FROZEN_PENDING_PROSPECTIVE_EVIDENCE`; `orders_allowed=false`.

## What this project demonstrates

- causal multi-horizon signal construction and train-only calibration;
- constrained cross-asset portfolio construction with explicit transaction and borrow costs;
- fixed-trade cost stress rather than reoptimization under a new cost assumption;
- frozen protocols, machine-readable manifests and reproducible negative/positive evidence.

## Repository contents

- `scripts/evaluate_tsmom_v33_t1.py` — standalone T1 evaluator.
- `backtest/` and `portfolio/` — cost-aware risk-budgeted portfolio engine.
- `docs/TSMOM_V33_T1_PROTOCOL.md` — frozen public protocol.
- `reports/` — T1 daily results, rebalances, cost stress and freeze record.
- `tests/` — causal signal and independent-horizon checks.

## Reproduce

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
pytest
python -m scripts.evaluate_tsmom_v33_t1 --source /path/to/etf_daily.csv
```

The source must be the frozen long-form adjusted ETF panel described by the report manifest.
Historical backtests are research evidence, not a guarantee of future performance.
