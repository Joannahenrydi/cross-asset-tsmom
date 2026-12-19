"""Local score-weight perturbations. Never modify the frozen evaluator."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import pandas as pd

from scripts import evaluate_tsmom_v33_t1 as v

OUT = Path("reports/robustness")
GRID = {"equal": (1, 1, 1), "fast_plus": (4, 3, 3), "medium_plus": (3, 4, 3),
        "slow_plus": (3, 3, 4), "fast_minus": (2, 4, 4), "medium_minus": (4, 2, 4),
        "slow_minus": (4, 4, 2)}


def replay(job):
    source, key = job
    data = v.load_data(source, v.DEVELOPMENT[1])
    scores = v.independent_horizon_scores(data)
    calibrated = []
    for h in v.HORIZONS:
        fit = v.calibrate(scores[h], data["returns"])
        if fit["status"] != "ADMITTED":
            raise ValueError(fit)
        calibrated.append(scores[h] * fit["slope"])
    w = GRID[key]
    score = sum(x * k for x, k in zip(calibrated, w)) / sum(w)
    result = v.run_candidate(score, data)
    if result.status != "COMPLETED":
        raise ValueError(result.reason)
    print(key, "completed", flush=True)
    return result.daily.net_return.loc[slice(*v.DEVELOPMENT)].rename(key)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("--workers", type=int, default=2)
    args = parser.parse_args()
    if v.sha256(args.source) != json.loads(Path("reports/T1_FREEZE.json").read_text())["source_sha256"]:
        raise ValueError("Wrong ETF snapshot")
    with ProcessPoolExecutor(args.workers) as pool:
        panel = pd.concat(pool.map(replay, [(args.source, k) for k in GRID]), axis=1)
    OUT.mkdir(exist_ok=True)
    panel.to_csv(OUT / "local_panel.csv")
