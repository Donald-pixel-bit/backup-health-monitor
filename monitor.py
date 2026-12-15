import json

with open("targets.json") as f:
    cfg = json.load(f)

print("Monitoring bucket:", cfg["bucket"])
