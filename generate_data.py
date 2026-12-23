import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from sqlalchemy import text

from tokenmaster.db import engine
from tokenmaster.pricing import PRICING

DAYS = 90
rng = np.random.default_rng(42)

FEATURES = {
    # model, requests per day, avg input tokens, avg output tokens
    "chatbot":   ("medium-model", 400, 800, 300),
    "search":    ("small-model", 900, 300, 80),
    "summaries": ("large-model", 150, 3000, 600),
}

start = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0) - timedelta(days=DAYS)
frames = []

for feature, (model, per_day, avg_in, avg_out) in FEATURES.items():
    in_price, out_price = PRICING[model]
    for day in range(DAYS):
        n = rng.poisson(per_day)
        inp = rng.lognormal(np.log(avg_in), 0.4, n).astype(int)
        out = rng.lognormal(np.log(avg_out), 0.4, n).astype(int)
        seconds = rng.integers(0, 86400, n)
        frames.append(pd.DataFrame({
            "ts": [start + timedelta(days=day, seconds=int(s)) for s in seconds],
            "model": model,
            "feature": feature,
            "input_tokens": inp,
            "output_tokens": out,
            "cached_tokens": 0,
            "latency_ms": rng.lognormal(np.log(900), 0.5, n),
            "status": np.where(rng.random(n) < 0.02, "error", "ok"),
            "cost_usd": (inp * in_price + out * out_price) / 1_000_000,
        }))

df = pd.concat(frames, ignore_index=True)

with engine.begin() as conn:
    conn.execute(text("DELETE FROM requests"))

df.to_sql("requests", engine, if_exists="append", index=False, chunksize=5000)
print(f"Inserted {len(df):,} rows")

