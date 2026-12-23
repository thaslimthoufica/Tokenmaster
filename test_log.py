from tokenmaster.tracker import log_request

cost = log_request("chatbot", "medium-model", 800, 300, latency_ms=950)
print("logged, cost:", cost)