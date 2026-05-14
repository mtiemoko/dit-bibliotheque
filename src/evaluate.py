import json

metrics = {
    "rmse": 0.8,
    "mae": 0.6
}

with open("metrics/metrics.json", "w") as f:
    json.dump(metrics, f)