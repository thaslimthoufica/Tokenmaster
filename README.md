# 🪙 TokenMaster

Is your AI paying for itself? TokenMaster tracks AI token cost against revenue and shows the ROI of each AI feature.

Live Demo Link : https://tokenmaster.streamlit.app/

> All data in this demo is **synthetic**. Prices, token counts and revenue are hypothetical.

![Dashboard](pictures/dashboard.png)

## What it does
- Logs every AI call (tokens, cost, latency) to SQL Server
- Compares cost against revenue per feature
- Shows ROI, daily cost vs revenue, spend by model and latency
- Flags unusual spend spikes with a rolling z-score

## Quick demo (no database needed)
```bash
pip install -r requirements.txt
set TOKENMASTER_DEMO=1        # Windows (Mac/Linux: export TOKENMASTER_DEMO=1)
streamlit run app.py
```

## Full setup (SQL Server)
1. Run `schema.sql` in SSMS
2. `pip install -r requirements-local.txt`
3. Set `SERVER` in `tokenmaster/db.py`
4. `python generate_data.py` then `python generate_revenue.py`
5. `streamlit run app.py`

## Use it in your own code
```python
from tokenmaster.tracker import log_request, log_revenue

log_request("chatbot", "medium-model", input_tokens=800, output_tokens=300)
log_revenue("chatbot", 12.50)
```

## How it works
ROI = (revenue − cost) ÷ cost, computed per feature. Spend spikes are days where cost is more than 3 standard deviations above the prior 7-day average.

## Tests
```bash
pytest
```

## Stack
Python, pandas, SQL Server, SQLAlchemy, Streamlit

## Roadmap
FastAPI ingestion endpoint, CSV/Stripe revenue import, budget alerts, forecasting
