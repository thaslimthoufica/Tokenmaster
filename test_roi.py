from tokenmaster.roi import (load_requests, load_revenue,
                             daily_trend, detect_spikes)

req, rev = load_requests(), load_revenue()
trend = daily_trend(req, rev)

print(trend.head())
print("Real spikes found:", len(detect_spikes(trend["cost"])))

fake = trend["cost"].copy()
fake.iloc[50] *= 5          # inject a 5x cost day
print(detect_spikes(fake).round(2))