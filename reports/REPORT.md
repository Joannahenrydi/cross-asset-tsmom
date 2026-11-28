# TSMOM v33 T1 Result Report

## Decision

`T1_FROZEN_PENDING_PROSPECTIVE_EVIDENCE`

T1 treats 63-, 126- and 252-session trend horizons as independently calibrated alpha sleeves and
combines them at equal weight. It preserves the frozen defensive confirmation, cost model and
risk-budgeted portfolio construction.

| Period | Net CAGR | Net Sharpe | Max drawdown | Annual turnover |
|---|---:|---:|---:|---:|
| 2008–2016 train | 2.36% | 1.159 | -5.18% | 0.406 |
| 2017–2020 reused development | 5.31% | 1.076 | -7.33% | 0.810 |
| Development, doubled transaction cost | 5.29% | 1.073 | -7.33% | 0.810 |

The candidate improved development CAGR relative to the v19 control without using additional
leverage. The fixed-trade doubled-cost result remained positive. These are encouraging historical
diagnostics, but the development period was repeatedly inspected and the later 2021–2024 history
has also been viewed elsewhere. Neither interval can provide new independent OOS evidence.

T1 is frozen without further parameter adjustment. It requires an irreversible, timestamped
prospective record before any paper/live-trading conclusion. `orders_allowed=false`.
