# How much confidence does a Sharpe of 1.076 warrant?

**The sign held up across nearby weights. The ranking did not.** All seven mixes earned positive net returns on the same 1,007 development sessions. In 70 complementary splits, the winner on one half finished below the median on the other half 36 times and exactly at the median 19 times. There is little reason to replace the frozen equal weights with the historical winner.

This is a retrospective audit of **2017–2020**, a reused development window. No 2021–2024 returns enter the analysis. Keep T1 frozen and orders disabled. The next decision requires independent prospective observations.

![Intervals, selection sensitivity, horizon weight heatmap and rank distribution](robustness.png)

## 1. Sampling uncertainty

The [archived daily ledger](../T1_independent_horizons_daily.csv) gives annualized net Sharpe 1.076 using 252 sessions, sample standard deviation and zero cash rate. Daily skewness was −0.882 and Pearson kurtosis 12.60. All inference below is conditional on the historical data and the chosen strategy.

| Question | Result | Interpretation |
|---|---|---|
| Is the daily mean positive? | Newey–West t = 2.228 at lag 10. One-sided p = 0.0129, two-sided p = 0.0259. | Nominal evidence before correcting for selection. |
| How precise is the Sharpe estimate? | 95% circular block bootstrap interval **0.062–2.240** at 10 sessions. | A near-zero Sharpe remains plausible. |
| Does one year dominate? | Omitting 2019 gives 0.687. Omitting 2018 gives 1.817. | The sign survives each omission but the magnitude varies considerably. |
| How difficult is the hurdle? | PSR against annual Sharpe 0, 0.5 and 1.0 is **98.1%, 86.7% and 55.8%**. | Little evidence that true Sharpe exceeds 1.0 under this approximation. |

[HAC estimates](hac.csv) use Bartlett weights, asymptotic normal tails and lags 0, 5, 10, 21 and 63. Ten matches the rebalance interval. [Bootstrap intervals](bootstrap.csv) use 10,000 circular draws per block length, seed 3300 plus block length, random starts with replacement and truncation to 1,007 days. These percentile intervals assume approximate stationarity and omit strategy selection. [Year omissions](omit_year.csv) delete observations from the fixed ledger without retraining.

[Probabilistic Sharpe ratios](statistics.json) use the normal CDF of (daily Sharpe minus daily hurdle) times √(n−1), divided by √(1 − skew × daily Sharpe + (Pearson kurtosis − 1) × daily Sharpe² / 4). This moment approximation assumes independent observations. It is separate from the serial-dependence diagnostics above and gives no probability of future trading success.

## 2. What if the researcher tried many strategies?

The [historical registry](trial_registry.csv) records identifiable comparisons from the [protocol](../../docs/TSMOM_V33_T1_PROTOCOL.md) and [result report](../REPORT.md). T2 and T3 return paths and the full search history are missing. Version 33 does not establish 33 trials. A doubled-cost run reuses trades and adds no independently selected model.

| Assumed trial count | Annual Sharpe hurdle | Scenario DSR | Bonferroni p |
|---:|---:|---:|---:|
| 1 | 0.000 | 98.1% | 0.0129 |
| 3 | 0.426 | 89.5% | 0.0388 |
| 7 | 0.693 | 77.0% | 0.0905 |
| 10 | 0.787 | 71.1% | 0.1293 |
| 33 | 1.056 | 51.5% | 0.4268 |
| 100 | 1.265 | 35.7% | 1.0000 |

For DSR, assume independent zero-mean Gaussian trial Sharpes with annual dispersion 0.50. The expected maximum approximation weights normal quantiles at 1−1/N and 1−1/(Ne) by 1−Euler’s constant and Euler’s constant. Apply PSR at that hurdle. At ten trials, changing dispersion from 0.25 to 1.00 moves DSR from 90.6% to 16.8%. [All scenarios](selection.csv) are assumptions, not estimates of the historical search.

Bonferroni uses the assumed total number of tests times the one-sided lag-10 HAC p-value, capped at one. It allows dependence across tests. With four tests the adjusted p already exceeds 0.05. The actual family size is unknown.

## 3. Would tuning horizon weights have helped?

[Seven diagnostic trials](local_trials.csv) perturb the weights of the calibrated 63-, 126- and 252-session scores before optimization. Each run uses the same training procedure, trading constraints and costs. Net Sharpe ranges from 0.907 to 1.115. Correlations with the archive exceed 0.95. The best full-window improvement over equal weights is just 0.039.

For combinatorially symmetric cross-validation, divide the [aligned panel](local_panel.csv) into nearly equal contiguous blocks. Select the highest net Sharpe on every half-block combination and rank that choice on its complement from worst to best. Use average ranks for ties. Rank divided by eight is the normalized rank. [All 342 splits](splits.csv) preserve the original portfolio paths.

| Blocks | Splits | Strictly below median | At or below median (local PBO) |
|---:|---:|---:|---:|
| 6 | 20 | 55.0% | 75.0% |
| 8 | 70 | 51.4% | 78.6% |
| 10 | 252 | 64.3% | 80.2% |

With seven choices, fourth place counts under the nonpositive-logit convention. The 19 fourth-place finishes explain the large gap at eight blocks. Splits overlap, are not independent and can mix earlier and later dates. This measures local rank instability. **Historical search-wide PBO and DSR remain unidentified.** The six perturbations were introduced after the original study. No new candidate was selected.

## 4. Provenance and reproduction

The [freeze record](../T1_FREEZE.json) matches the [ETF input snapshot](https://github.com/Joannahenrydi/defensive-tsmom-v19-locked-test/blob/ec7287e/inputs/etf_daily.csv). The public evaluator, protocol and evaluation table differ from their listed SHA-256 hashes, including at initial publication (0523a1a). The cause is unresolved. The [audit](provenance.csv) preserves both values. Blank expected hashes indicate unlisted ledgers. The equal-weight replay differed from archived daily net returns by at most **5.44 × 10⁻¹⁰** on this machine. Numerical agreement does not authenticate the original files.

From the repository root, use the committed panel for a lightweight reproduction.

```bash
python -m pip install -e '.[dev]' matplotlib
python -m scripts.robustness
python -m scripts.plot_robustness
python -m pytest -q
```

To regenerate the panel first, run the command below with the linked snapshot, then repeat the diagnostics. The grid checks the source digest and cuts the input at December 2020. The analysis rejects a daily baseline discrepancy above 1e-7. Optimizer differences can vary by platform.

```bash
python -m scripts.robustness_grid /path/to/etf_daily.csv --workers 2
```

Method references: Bailey and López de Prado, *The Sharpe Ratio Efficient Frontier* (2012) and *The Deflated Sharpe Ratio* (2014). Bailey et al., *The Probability of Backtest Overfitting* (2017).
