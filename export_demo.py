from pathlib import Path
from tokenmaster.roi import load_requests, load_revenue

Path("data").mkdir(exist_ok=True)
load_requests().to_csv("data/requests.csv.gz", index=False)
load_revenue().to_csv("data/revenue.csv.gz", index=False)
print("exported")