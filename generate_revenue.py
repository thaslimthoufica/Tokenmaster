import numpy as np
import pandas as pd
from sqlalchemy import text

from tokenmaster.db import engine

rng = np.random.default_rng(7)

# Hypothetical revenue earned per AI call (USD)
VALUE_PER_CALL = {
    "chatbot": 0.012,
    "search": 0.0004,
    "summaries": 0.06,
}

query = text("""
    SELECT CAST(ts AS DATE) AS revenue_date, feature, COUNT(*) AS calls
    FROM requests
    GROUP BY CAST(ts AS DATE), feature
""")

with engine.connect() as conn:
    daily = pd.read_sql(query, conn)

daily["revenue_usd"] = [
    calls * VALUE_PER_CALL[f] * rng.normal(1, 0.1)
    for f, calls in zip(daily["feature"], daily["calls"])
]

with engine.begin() as conn:
    conn.execute(text("DELETE FROM revenue"))

daily[["revenue_date", "feature", "revenue_usd"]].to_sql(
    "revenue", engine, if_exists="append", index=False
)
print(f"Inserted {len(daily)} revenue rows")

