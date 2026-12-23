import os
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"


def use_demo():
    if os.environ.get("TOKENMASTER_DEMO") == "1":
        return True
    try:
        import pyodbc  # noqa: F401
    except ImportError:
        return True
    return False


def load_requests():
    if use_demo():
        df = pd.read_csv(DATA / "requests.csv.gz", parse_dates=["ts"])
    else:
        from .db import engine
        df = pd.read_sql("SELECT * FROM requests", engine)
    df["cost_usd"] = df["cost_usd"].astype(float)
    return df


def load_revenue():
    if use_demo():
        df = pd.read_csv(DATA / "revenue.csv.gz", parse_dates=["revenue_date"])
    else:
        from .db import engine
        df = pd.read_sql("SELECT * FROM revenue", engine)
    df["revenue_usd"] = df["revenue_usd"].astype(float)
    return df


def roi_by_feature(req, rev):
    cost = req.groupby("feature").agg(
        calls=("id", "count"),
        cost=("cost_usd", "sum"),
    )
    revenue = rev.groupby("feature")["revenue_usd"].sum().rename("revenue")
    df = cost.join(revenue)
    df["net"] = df["revenue"] - df["cost"]
    df["roi"] = df["net"] / df["cost"]
    return df.sort_values("roi", ascending=False)


def daily_trend(req, rev):
    req = req.copy()
    req["date"] = pd.to_datetime(req["ts"]).dt.normalize()
    cost = req.groupby("date")["cost_usd"].sum().rename("cost")

    rev = rev.copy()
    rev["date"] = pd.to_datetime(rev["revenue_date"])
    revenue = rev.groupby("date")["revenue_usd"].sum().rename("revenue")

    return pd.concat([cost, revenue], axis=1).fillna(0).sort_index()


def detect_spikes(daily_cost, window=7, z=3.0, min_jump=0.5):
    mean = daily_cost.rolling(window).mean().shift(1)
    std = daily_cost.rolling(window).std().shift(1)
    zscore = (daily_cost - mean) / std
    out = pd.DataFrame({"cost": daily_cost, "expected": mean, "zscore": zscore})
    return out[(out["zscore"] > z) & (out["cost"] > out["expected"] * (1 + min_jump))]