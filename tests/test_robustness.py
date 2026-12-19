import numpy as np
import pandas as pd
import pytest

from scripts.robustness import bootstrap, cscv, hac, psr, read, sr, threshold


def test_archive_and_replay():
    y, panel, _ = read()
    assert len(y) == 1007 and y.index.max().year == 2020
    assert sr(y) == pytest.approx(1.075971237)
    assert panel.shape == (1007, 7)
    assert (panel.equal-y).abs().max() < 1e-7


def test_hac_vs_bartlett_matrix():
    x = np.array([.1, .2, -.3, .05, .3])
    u = x - x.mean()
    k = np.maximum(0, 1 - np.abs(np.subtract.outer(np.arange(5), np.arange(5)))/3)
    assert hac(x, 2) == pytest.approx(x.sum()/np.sqrt(u @ k @ u))


def test_probabilities_and_hurdles():
    x = np.array([.1, .2, -.3, .05, .3])
    assert psr(x, sr(x)) == pytest.approx(.5)
    assert threshold(1, .5) == 0
    assert psr(x, 0) > psr(x, threshold(10, .5)) > psr(x, threshold(100, .5))


def test_block_resampling():
    x = np.arange(15.)-5
    np.testing.assert_allclose(bootstrap(x, len(x), 125), sr(x))
    np.testing.assert_array_equal(bootstrap(x, 3, 300), bootstrap(x, 3, 300))


def test_complementary_selection():
    x = pd.DataFrame({"a": [1, 2, -2, -1], "b": [-2, -1, 1, 2]})
    rows = cscv(x, 2)
    assert [r["winner"] for r in rows] == ["a", "b"]
    assert all(r["rank"] == 1/3 for r in rows)


def test_local_splits():
    _, panel, _ = read()
    rows = cscv(panel, 8)
    assert len(rows) == 70
    assert sum(r["rank"] < .5 for r in rows) == 36
    assert sum(r["below_or_equal"] for r in rows) == 55
