# Cross-asset trend T1 | Historical validation audit

**Independent OOS unavailable.** Freeze retained. No live deployment. The first window is historical development including calibration. The second is reused validation, also development evidence. No new test was carved out of previously inspected history. The previously inspected 2021–24 window is excluded. Earlier 2007 observations provide warm-up only.

| Evidence | Sessions | Net Sharpe [95%] | Net CAGR | Max DD | Calmar | Vol | Turnover × | Trading / borrow bp |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Development 2008-01-02 to 2016-12-30 | 2267 | 1.159 [0.415, 1.967] | 2.36% | -5.18% | 0.456 | 2.03% | 0.41 | 0.82 / 6.24 |
| Reused validation 2017-01-03 to 2020-12-31 | 1007 | 1.076 [0.171, 2.269] | 5.31% | -7.33% | 0.724 | 4.92% | 0.81 | 1.64 / 7.52 |
| Independent OOS | 0 | — | — | — | — | — | — | — |

![Validation wealth and underwater curve](paths.png)

## What survived scrutiny?

The current-close 200-session filter uses information unavailable before that close. Volatility, turnover eligibility inputs and skipped momentum have lags. The [calibrator](../scripts/evaluate_tsmom_v33_t1.py) requires five-session labels completed by 2016-12-30. The [engine](../backtest/cross_asset_budget.py) earns today's return on opening weights and charges pending execution costs next session. Same-close implementability remains unverified. The broad ETF list is retrospective.

Seven [weight mixes](../reports/robustness/local_trials.csv) span Sharpe 0.907–1.115. Keep equal weights. The negative 2018 contrasts with 2017 and 2019. The original evaluator, protocol and evaluation hashes disagree with the [old freeze](../reports/robustness/provenance.csv). This snapshot pins the available bytes without resolving that discrepancy. v19's holdout belongs to another strategy.

[ETF ranking diagnostic](signal_ic.csv) uses month-end scores, next close entry and 21 sessions to exit, excluding outcomes crossing annual fold ends. Of 48 dates, 41 are evaluable. Mean Spearman IC **0.0314**, ICIR **0.112** (mean/sample SD, no annualization). This auxiliary test uses available pairs and may have overlapping outcomes. It does not replicate the trading horizon. Annual prefix scores matched full-sample scores to pandas tolerance. Use the [pinned ETF input](https://github.com/Joannahenrydi/defensive-tsmom-v19-locked-test/blob/4fdbda070c52a86beb8f3c6bca50c63ab066e983/inputs/etf_daily.csv) with python -m validation.etf_signal /path/to/etf_daily.csv. Only data through 2020 enter the scores.

## Walk-forward and stress tests

[All annual folds](walk_forward.csv) score the frozen return path without resetting holdings. Each expanding prefix estimates next-year volatility only. No signal parameters are refitted. This is ledger-level walk-forward validation, not a fresh raw-data training run. Fold Sharpe ratios in order: 2017 (2.914), 2018 (-0.115), 2019 (3.168), 2020 (0.844). The [source snapshot](https://github.com/Joannahenrydi/cross-asset-tsmom/tree/7edd099db0528b744f73ad8e41b02ae14246e332) and [digest manifest](freeze.json) pin the evidence. Public archives cannot exclude upstream restatements or survivor selection.

The [benchmark](https://github.com/Joannahenrydi/multi-strategy-portfolio-v1/blob/c79cebcde5ab5f5a8190802d32f4b89f2a4fa7e0/reports/multi_strategy_v1/strategy_returns_daily.csv) is BIL with CAGR 1.21%. [Regime means](regimes.csv) after negative versus nonnegative prior S&P 500 price returns were 2.55 versus 1.75 bp/day. The bundled [context](context.csv) uses the sign of the previous available close-to-close move from [FRED SP500](https://fred.stlouisfed.org/series/SP500). This descriptive split was never used to place trades.

Gross Sharpe 1.095. [Fixed-trade stresses](stress.csv) give Sharpe 1.059 with 10 additional bp per unit turnover and 0.927 with a hypothetical 100 bp annual gross capital charge. Financing is a hurdle, not observed margin interest. Extra borrow applies to (gross − net)/2. Turnover and costs are annualized sums. Risky fraction scenarios mix with the benchmark daily without additional rebalancing fees. No fill response, capacity model or parameter selection.

## Inference and reproduction

252 sessions per year, sample volatility, zero-rate Sharpe, geometric CAGR, drawdown from initial wealth one and Calmar = CAGR / absolute drawdown. [Circular paired bootstrap](inference.csv) uses 4,000 draws with fixed seeds, 21-session primary blocks and 5/63 sensitivities. Percentile intervals describe standalone Sharpe. The separate two-sided centered test concerns mean net return minus benchmark, p=0.0620, Bonferroni p=0.2479 across T1, Dual, 50/50 and R01. No adjustment for all historical experimentation is possible. [Deflated Sharpe scenarios](selection.csv) assume 10/100/1,000 independent trials, zero null mean and 0.5 annual Sharpe dispersion with skew and Pearson kurtosis correction. Unknown search breadth, serial dependence and shared assets preclude a calibrated DSR. These are exploratory diagnostics.

Run from repository root using Python 3.12.

```bash
python -m pip install -r validation/requirements.txt
python -m unittest discover -s validation
python validation/replay.py
```

[Full metrics](periods.csv) · [Prospective logging and limitations](PAPER.md). Original results and release tags are retained.
