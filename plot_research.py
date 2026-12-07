"""Generate the README research figure from the repository's source results."""

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
from pathlib import Path

ROOT = Path(__file__).resolve().parent
plt.rcParams.update({
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.titleweight": "bold",
    "axes.labelcolor": "#24364a",
    "text.color": "#152538",
    "grid.alpha": 0.2,
    "svg.hashsalt": "research-figure",
})

import csv
from datetime import date

import numpy as np

source = ROOT / "reports/T1_independent_horizons_daily.csv"
with source.open(newline="") as stream:
    rows = [row for row in csv.DictReader(stream)
            if "2017-01-01" <= row["session"] <= "2020-12-31"]
dates = [date(2016, 12, 31), *(date.fromisoformat(row["session"]) for row in rows)]
nav = np.r_[1.0, np.cumprod(1 + np.array([float(row["net_return"]) for row in rows]))]
drawdown = 100 * (nav / np.maximum.accumulate(nav) - 1)

fig, (equity, risk) = plt.subplots(2, 1, figsize=(9.4, 5.7), sharex=True,
                                  height_ratios=(2, 1), layout="constrained")
equity.set_title("TSMOM v33 T1 | Net equity and drawdown", loc="left")
equity.plot(dates, nav, color="#16697a", linewidth=1.6)
equity.axhline(1, color="#66798b", linestyle="--", linewidth=0.8)
equity.set_ylabel("Growth of 1")
risk.fill_between(dates, drawdown, 0, color="#bf644b", alpha=0.70)
risk.set_ylabel("Drawdown (%)")
risk.set_xlabel(f"2017–2020 reused development | Max drawdown {drawdown.min():.2f}%")
for axis in (equity, risk):
    axis.grid(axis="y")

output = ROOT / "figures/research.svg"
output.parent.mkdir(exist_ok=True)
fig.savefig(output, facecolor="white", metadata={"Date": None})
plt.close(fig)
svg = output.read_text(encoding="utf-8")
output.write_text("\n".join(line.rstrip() for line in svg.splitlines()) + "\n", encoding="utf-8")
