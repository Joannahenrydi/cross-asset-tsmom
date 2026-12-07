# Defensive TSMOM v33 — Frozen T1 Candidate

## Executive Summary

Defensive TSMOM v33 T1 is a frozen cross-asset trend candidate.

## Key Findings

- The frozen T1 candidate returned **5.31% net CAGR**, **1.076 net Sharpe** and **−7.33% maximum drawdown** on reused 2017–2020 development data.
- Doubling modeled transaction costs reduced net Sharpe to **1.073**. Independent prospective validation is pending.

## Research Figure

![Rebased net equity and drawdown over reused 2017–2020 development data, after modeled transaction and borrow costs. Independent prospective validation remains pending.](figures/research.svg)

Rebased net equity and drawdown over reused 2017–2020 development data, after modeled transaction and borrow costs. Independent prospective validation remains pending.

Regenerate from the repository root with `python -m pip install matplotlib==3.11.2 numpy==2.5.3` and `python plot_research.py`.

## Research Question

Can independently calibrated trend horizons be combined into a cost-aware diversified portfolio?

## Mathematical Framework

Equal-weight three horizon sleeves, each subject to portfolio and risk constraints.

## Data & Assumptions

Historical 2008–2016 training and reused 2017–2020 development. Net results include spread, slippage, impact and a 1% annual borrow proxy.

## Model Architecture

63-, 126- and 252-session sleeves use train-only calibration and cost-aware portfolio construction.

## Experimental Design

Compare the frozen baseline with a fixed-trade doubled transaction cost diagnostic.

## Results

Development net Sharpe was 1.076 at baseline and 1.073 at doubled transaction costs.

## Validation

Historical development and cost stress are documented in the [frozen protocol](docs/TSMOM_V33_T1_PROTOCOL.md).

## Failure Analysis

The research excluded rejected v33 overlays. Reused development results cannot establish independent performance.

## Reproducibility

See [Reproduce](#reproduce) for commands and [the freeze record](reports/T1_FREEZE.json) for settings.

## Limitations

Prospective evidence is pending.

## Research Status

**Frozen candidate.** Independent prospective validation pending.

## Detailed Research Notes

This repository isolates the most strongly supported candidate from the broader defensive TSMOM
research: three separately calibrated 63/126/252-session trend sleeves combined at equal weight.
Rejected v33 overlays and unrelated strategy versions are intentionally excluded.

### Historical evidence

| Period | Net CAGR | Net Sharpe | Max drawdown |
|---|---:|---:|---:|
| 2008–2016 train | 2.36% | 1.159 | -5.18% |
| 2017–2020 reused development | 5.31% | 1.076 | -7.33% |
| 2017–2020, doubled transaction cost | 5.29% | 1.073 | -7.33% |

The development period was repeatedly inspected during earlier research. These figures are not an
independent OOS result and do not prove future profitability. The candidate is frozen under
`T1_FROZEN_PENDING_PROSPECTIVE_EVIDENCE`; `orders_allowed=false`.

### What this project demonstrates

- causal multi-horizon signal construction and train-only calibration;
- constrained cross-asset portfolio construction with explicit transaction and borrow costs;
- fixed-trade cost stress rather than reoptimization under a new cost assumption;
- frozen protocols, machine-readable manifests and reproducible negative/positive evidence.

### Repository contents

- `scripts/evaluate_tsmom_v33_t1.py` — standalone T1 evaluator.
- `backtest/` and `portfolio/` — cost-aware risk-budgeted portfolio engine.
- `docs/TSMOM_V33_T1_PROTOCOL.md` — frozen public protocol.
- `reports/` — T1 daily results, rebalances, cost stress and freeze record.
- `tests/` — causal signal and independent-horizon checks.

### Reproduce

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
pytest
python -m scripts.evaluate_tsmom_v33_t1 --source /path/to/etf_daily.csv
```

The source must be the frozen long-form adjusted ETF panel described by the report manifest.
Historical backtests are research evidence, not a guarantee of future performance.
