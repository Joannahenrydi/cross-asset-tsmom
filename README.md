# Cross-asset trend | Three horizons after costs

**[Validation audit · Cross-asset trend T1](validation/README.md)** — Reused validation Sharpe 1.076 (95% block interval 0.171 to 2.269). No independent OOS observation is claimed.

**Does combining 63-, 126- and 252-session trend signals remain profitable when modeled costs double?**

On reused 2017–2020 development data, net CAGR was **5.31%** and maximum drawdown was **7.33%**. Net Sharpe moved from **1.076 to 1.073** when transaction costs doubled on identical trades.

**Decision** — Keep v33 T1 frozen for independent validation. The [v19 holdout](https://github.com/Joannahenrydi/defensive-tsmom-v19-locked-test) tested a different rule.

[Frozen protocol](docs/TSMOM_V33_T1_PROTOCOL.md) · [Reproduce the study](#reproduce) · [Research portfolio](https://github.com/Joannahenrydi)

![Net equity and drawdown on reused development data](figures/research.svg)

## [How robust is the 1.076 Sharpe?](reports/robustness/README.md)

The 95% block bootstrap interval spans **0.062–2.240**. Seven weight mixes remained positive, but the winner ranked below the median on 36 of 70 complementary splits. The original search history is incomplete. The [replay audit](reports/robustness/README.md#4-provenance-and-reproduction) documents three freeze-hash mismatches despite close numerical agreement.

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

### Figure generation

Regenerate from the repository root with `python -m pip install matplotlib==3.11.2 numpy==2.5.3` and `python plot_research.py`.
