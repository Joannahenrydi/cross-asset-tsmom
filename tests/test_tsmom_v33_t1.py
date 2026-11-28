import numpy as np
import pandas as pd

from scripts.evaluate_tsmom_v33_t1 import HORIZONS, independent_horizon_scores


def synthetic_data(periods=340):
    index = pd.bdate_range("2010-01-04", periods=periods)
    close = pd.DataFrame(index=index)
    close["UP"] = 100 * np.exp(np.arange(periods) * 0.002)
    close["DOWN"] = 100 * np.exp(np.arange(periods) * -0.002)
    returns = close.pct_change(fill_method=None)
    eligibility = pd.DataFrame(True, index=index, columns=close.columns)
    return {"close": close, "returns": returns, "eligibility": eligibility}


def test_three_horizons_are_independent_and_directional():
    scores = independent_horizon_scores(synthetic_data())
    assert tuple(scores) == HORIZONS
    for score in scores.values():
        assert score.iloc[-1].UP > 0
        assert score.iloc[-1].DOWN < 0


def test_future_prices_do_not_change_prior_scores():
    data = synthetic_data()
    cutoff = data["close"].index[-21]
    original = independent_horizon_scores(data)
    changed = {key: value.copy() for key, value in data.items()}
    changed["close"].loc[changed["close"].index > cutoff] *= 3
    changed["returns"] = changed["close"].pct_change(fill_method=None)
    revised = independent_horizon_scores(changed)
    for horizon in HORIZONS:
        pd.testing.assert_frame_equal(original[horizon].loc[:cutoff], revised[horizon].loc[:cutoff])
