import pandas as pd

from tokenmaster.pricing import compute_cost
from tokenmaster.roi import roi_by_feature, daily_trend, detect_spikes


def make_data():
    req = pd.DataFrame({
        "id": [1, 2, 3],
        "feature": ["a", "a", "b"],
        "cost_usd": [1.0, 1.0, 4.0],
        "ts": pd.to_datetime(["2026-01-01", "2026-01-01", "2026-01-02"]),
    })
    rev = pd.DataFrame({
        "feature": ["a", "b"],
        "revenue_usd": [6.0, 2.0],
        "revenue_date": pd.to_datetime(["2026-01-01", "2026-01-02"]),
    })
    return req, rev


def test_compute_cost():
    assert abs(compute_cost("medium-model", 1_000_000, 1_000_000) - 18.0) < 1e-9


def test_roi_by_feature():
    req, rev = make_data()
    table = roi_by_feature(req, rev)
    assert table.loc["a", "roi"] == 2.0      # (6 - 2) / 2
    assert table.loc["b", "roi"] == -0.5     # (2 - 4) / 4
    assert table.index[0] == "a"             # best feature first


def test_daily_trend():
    req, rev = make_data()
    trend = daily_trend(req, rev)
    assert len(trend) == 2
    assert trend.loc["2026-01-01", "cost"] == 2.0
    assert trend.loc["2026-01-02", "revenue"] == 2.0


def test_spike_detected():
    s = pd.Series([10.0, 11, 9, 10, 10, 11, 9, 10, 100])
    assert len(detect_spikes(s)) == 1


def test_flat_series_has_no_spikes():
    s = pd.Series([10.0] * 12)
    assert len(detect_spikes(s)) == 0