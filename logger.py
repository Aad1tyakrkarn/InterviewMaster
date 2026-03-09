import json
from datetime import datetime

def log_data(data):
    entry = {
        "timestamp": str(datetime.now()),
        "data": data
    }

    with open("session_log.json", "a") as f:
        f.write(json.dumps(entry) + "\n")