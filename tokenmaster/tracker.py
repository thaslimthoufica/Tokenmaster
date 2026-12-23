from datetime import datetime
from sqlalchemy import text

from .db import engine
from .pricing import compute_cost

from datetime import datetime, date


def log_request(feature, model, input_tokens, output_tokens,
                latency_ms=None, status="ok", cached_tokens=0):
    cost = compute_cost(model, input_tokens, output_tokens)
    with engine.begin() as conn:
        conn.execute(
            text("""
                INSERT INTO requests
                (ts, model, feature, input_tokens, output_tokens,
                 cached_tokens, latency_ms, status, cost_usd)
                VALUES
                (:ts, :model, :feature, :inp, :out,
                 :cached, :lat, :status, :cost)
            """),
            {
                "ts": datetime.now(), "model": model, "feature": feature,
                "inp": input_tokens, "out": output_tokens,
                "cached": cached_tokens, "lat": latency_ms,
                "status": status, "cost": cost,
            },
        )
    return cost

def log_revenue(feature, revenue_usd, revenue_date=None, note=None):
    with engine.begin() as conn:
        conn.execute(
            text("""
                INSERT INTO revenue (revenue_date, feature, revenue_usd, note)
                VALUES (:d, :feature, :rev, :note)
            """),
            {
                "d": revenue_date or date.today(),
                "feature": feature,
                "rev": revenue_usd,
                "note": note,
            },
        )