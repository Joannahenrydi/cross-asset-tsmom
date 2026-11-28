# TSMOM v33 T1 — Frozen Protocol

This public repository isolates the frozen T1 candidate from the broader v33 ablation. It does not
include or optimize the rejected T2 class-budget or T3 cash/volatility overlays.

For each of the 45 frozen ETFs, construct separate 63-, 126- and 252-session absolute-momentum
signals, each skipping the most recent 21 sessions. Standardize by trailing 60-session volatility,
require directional agreement with the 200-session moving average and set signals below 0.25 in
absolute value to zero. Fit one zero-intercept slope per horizon using only 2008–2016 completed
forward labels. Combine the three calibrated expected-return sleeves at equal one-third weights.

The portfolio rebalances every ten sessions with an 8% annual volatility cap, 100% gross cap, 10%
single-name cap, 60% net cap, 25% turnover cap, liquidity limits and the previously frozen loose
macro factor/sleeve budgets. Costs include spread, slippage, square-root impact and a 1% annual
short-borrow proxy. A fixed-trade doubled-transaction-cost diagnostic is mandatory.

The 2017–2020 interval is reused development evidence. The previously inspected 2021–2024 period
is not a new OOS resource and is not loaded here. No parameter may be changed in response to these
results. `orders_allowed=false` until independent prospective evidence exists.
