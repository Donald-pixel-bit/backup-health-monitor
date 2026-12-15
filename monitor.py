import json
import os

with open("targets.json") as f:
    cfg = json.load(f)

age = int(os.environ.get("SNAPSHOT_AGE", "12"))
assert age <= cfg["max_age_hours"], "Backup snapshot is stale!"
print("Backup healthy:", cfg["bucket"], "age:", age, "hours")
