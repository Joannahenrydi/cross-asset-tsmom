"""Retrospective diagnostics for v33. No holdout observations or order APIs."""
import json
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import kurtosis, norm, rankdata, skew

from scripts.robustness_grid import GRID, OUT, v

BASE = Path("reports/T1_independent_horizons_daily.csv")
STRESS = Path("reports/T1_independent_horizons_2x_cost_daily.csv")
ROOT = np.sqrt(252)


def sr(x):
    return np.mean(x, axis=0) * ROOT / np.std(x, axis=0, ddof=1)


def hac(x, lag):
    u = x - x.mean()
    variance = u @ u
    for k in range(1, lag + 1):
        variance += 2 * (1 - k / (lag + 1)) * (u[k:] @ u[:-k])
    return x.sum() / np.sqrt(variance)


def psr(x, benchmark):
    s = sr(x) / ROOT
    variance = 1 - skew(x, bias=False)*s + (kurtosis(x, fisher=False, bias=False)-1)*s*s/4
    return norm.cdf((s - benchmark/ROOT) * np.sqrt(len(x)-1) / np.sqrt(variance))


def threshold(n, sigma):
    if n == 1:
        return 0.
    return sigma * ((1-np.euler_gamma)*norm.isf(1/n) + np.euler_gamma*norm.isf(1/(n*np.e)))


def bootstrap(x, block, draws=10000):
    rng = np.random.default_rng(3300 + block)
    samples = []
    for offset in range(0, draws, 250):
        starts = rng.integers(len(x), size=(min(250, draws-offset), -(-len(x)//block), 1))
        indices = (starts + np.arange(block)) % len(x)
        z = x[indices.reshape(len(starts), -1)[:, :len(x)]]
        samples.extend(z.mean(axis=1)*ROOT/z.std(axis=1, ddof=1))
    return np.quantile(samples, [.025, .5, .975])


def cscv(panel, blocks):
    chunks = np.array_split(np.arange(len(panel)), blocks)
    rows = []
    for split in combinations(range(blocks), blocks//2):
        inside = np.zeros(len(panel), dtype=bool)
        inside[np.concatenate([chunks[i] for i in split])] = True
        a, b = sr(panel[inside]), sr(panel[~inside])
        i = a.argmax()
        rank = rankdata(b)[i] / (len(b)+1)
        rows.append(dict(blocks=blocks, split=".".join(map(str, split)), winner=panel.columns[i],
                         within=a.iloc[i], complement=b.iloc[i], rank=rank, below_or_equal=rank <= .5))
    return rows


def read():
    freeze = json.loads(Path("reports/T1_FREEZE.json").read_text())
    paths = dict(evaluator=Path("scripts/evaluate_tsmom_v33_t1.py"),
                 protocol=Path("docs/TSMOM_V33_T1_PROTOCOL.md"), evaluation=Path("reports/evaluation.csv"),
                 baseline=BASE, stress=STRESS)
    audit = []
    for key, path in paths.items():
        audit.append(dict(path=str(path), actual=v.sha256(path), expected=freeze.get(key+"_sha256")))
    daily = pd.read_csv(BASE, index_col=0, parse_dates=True)
    stress = pd.read_csv(STRESS, index_col=0, parse_dates=True)
    if not daily.index.equals(stress.index) or not daily.index.is_unique or not daily.index.is_monotonic_increasing:
        raise ValueError("Invalid ledger index")
    for m, frame in [(1, daily), (2, stress)]:
        np.testing.assert_allclose(frame.net_return, daily.gross_return - m*daily.transaction_cost
                                   - daily.borrow_cost, atol=1e-12, rtol=0)
    y = daily.net_return.loc[slice(*v.DEVELOPMENT)]
    panel = pd.read_csv(OUT / "local_panel.csv", index_col=0, parse_dates=True)
    if not panel.index.equals(y.index) or list(panel) != list(GRID) or not np.isfinite(panel).all().all():
        raise ValueError("Unaligned diagnostic panel")
    np.testing.assert_allclose(panel.equal, y, rtol=0, atol=1e-7)
    return y, panel, audit


def main(out=OUT):
    out.mkdir(exist_ok=True, parents=True)
    y, panel, audit = read()
    x = y.to_numpy()
    pd.DataFrame(audit).to_csv(out / "provenance.csv", index=False)
    rows = []
    for k in (0, 5, 10, 21, 63):
        t = hac(x, k)
        rows.append(dict(lag=k, t=t, one_sided=norm.sf(t), two_sided=2*norm.sf(abs(t))))
    pd.DataFrame(rows).to_csv(out / "hac.csv", index=False)
    boot = [dict(block=k, **dict(zip(["lower", "median", "upper"], bootstrap(x, k))))
            for k in (5, 10, 21, 63)]
    pd.DataFrame(boot).to_csv(out / "bootstrap.csv", index=False)
    tests = []
    for n in (1, 3, 7, 10, 20, 33, 50, 100):
        for sigma in (.25, .5, 1.):
            cut = threshold(n, sigma)
            tests.append(dict(trials=n, dispersion=sigma, hurdle=cut, dsr=psr(x, cut),
                              bonferroni=min(1., n*norm.sf(hac(x, 10)))))
    pd.DataFrame(tests).to_csv(out / "selection.csv", index=False)
    rows = []
    for key, w in GRID.items():
        rows.append(dict(trial=key, **dict(zip(["h63", "h126", "h252"], np.array(w)/sum(w))),
                         sharpe=sr(panel[key]), correlation=panel[key].corr(y),
                         role="baseline replay" if key == "equal" else "post-hoc sensitivity"))
    pd.DataFrame(rows).to_csv(out / "local_trials.csv", index=False)
    pd.DataFrame([row for k in [6, 8, 10] for row in cscv(panel, k)]).to_csv(
        out / "splits.csv", index=False)
    pd.DataFrame([dict(excluded=yr, sharpe=sr(y[y.index.year != yr]))
                  for yr in y.index.year.unique()]).to_csv(out / "omit_year.csv", index=False)
    result = dict(sessions=len(x), sharpe=sr(x), skew=skew(x, bias=False),
                  pearson_kurtosis=kurtosis(x, fisher=False, bias=False),
                  max_replay_error=(panel.equal-y).abs().max(),
                  psr={str(b): float(psr(x, b)) for b in [0, .5, 1.]})
    (out / "statistics.json").write_text(json.dumps(result, indent=2)+"\n")


if __name__ == "__main__":
    main()
