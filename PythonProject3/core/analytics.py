import datetime
import json
import os

LOG_PATH = "lvrex_core/logs/usage.json"

def log_event(module: str, action: str, result: str):
    entry = {
        "timestamp": datetime.datetime.now().isoformat(),
        "module": module,
        "action": action,
        "result": result
    }
    os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)
    with open(LOG_PATH, "a") as f:
        f.write(json.dumps(entry) + "\n")

def summarize_logs(n=10):
    with open(LOG_PATH, "r") as f:
        lines = f.readlines()[-n:]
    return [json.loads(line) for line in lines]
