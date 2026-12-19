"""Visual summary of the archived diagnostic tables."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from scripts.robustness_grid import OUT


def main():
    navy, teal, orange = "#173550", "#00766D", "#B84525"
    plt.rcParams.update({"text.color": navy, "axes.spines.top": False, "axes.spines.right": False,
                         "axes.spines.left": False, "axes.spines.bottom": False})
    fig, ((a, b), (c, d)) = plt.subplots(2, 2, figsize=(12, 8))
    fig.subplots_adjust(left=.12, right=.96, top=.82, bottom=.13, wspace=.32, hspace=.55)
    fig.text(.05, .93, "Positive historical returns, uncertain strategy selection", size=21, weight="bold")
    fig.text(.05, .88, "Cross-asset trend  /  v33 T1  /  Reused development data, 2017–2020  /  1,007 sessions", size=12)
    boot = pd.read_csv(OUT / "bootstrap.csv")
    a.hlines(boot.index, boot.lower, boot.upper, color=teal, lw=4)
    a.scatter(boot["median"], boot.index, color=navy, zorder=3)
    a.set_yticks(boot.index, [f"{k} days" for k in boot.block])
    a.set(xlim=(0, 2.5), ylim=(3.5, -.5))
    sel = pd.read_csv(OUT / "selection.csv")
    for (sd, z), color in zip(sel.groupby("dispersion"), [teal, navy, orange]):
        b.plot(z.trials, 100*z.dsr, "o-", label=f"SD {sd:g}", color=color, ms=4)
    b.set_xscale("log")
    b.set_xticks([1, 3, 10, 33, 100], ["1", "3", "10", "33", "100"])
    b.set_ylim(-3, 125)
    b.set_yticks([0, 25, 50, 75, 100])
    b.legend(frameon=False, ncol=3, fontsize=9, loc="upper right")
    trials = pd.read_csv(OUT / "local_trials.csv")
    c.imshow(trials[["h63", "h126", "h252"]], cmap="BuGn", aspect="auto", vmin=.15, vmax=.5)
    c.set_xticks(range(3), ["63 days", "126 days", "252 days"])
    c.set_yticks(range(7), [f"{s:.3f}" for s in trials.sharpe])
    for i, row in trials.iterrows():
        for j, val in enumerate(row[["h63", "h126", "h252"]]):
            c.text(j, i, f"{val:.0%}" if i else "⅓", ha="center", va="center",
                   color="white" if val >= .4 else navy)
    z = pd.read_csv(OUT / "splits.csv")
    counts = z.loc[z.blocks == 8, "rank"].mul(8).value_counts().reindex(range(1, 8), fill_value=0)
    d.bar(counts.index, counts, color=[orange]*3 + ["#9AAAB3"] + [teal]*3)
    d.bar_label(d.containers[0], padding=2)
    d.set_ylim(0, counts.max()*1.25)
    d.set_xticks(range(1, 8), ["Worst", "2", "3", "Median", "5", "6", "Best"])
    for ax, title in zip([a,b,c,d], ["95% Sharpe intervals by block length", "Scenario DSR (%) vs. assumed trials",
                                      "Net Sharpe (left) by horizon weight", "Winner rank on the other half (70 splits)"]):
        ax.set_title(title, color=navy, loc="left", pad=12, weight="bold")
        ax.tick_params(length=0, colors=navy, pad=5)
    fig.text(.05, .04, "Dots in the interval chart show bootstrap medians. SD is assumed annual Sharpe dispersion. The seven weight mixes are retrospective diagnostics.", size=9)
    fig.savefig(OUT / "robustness.png", dpi=150)


if __name__ == "__main__":
    main()
