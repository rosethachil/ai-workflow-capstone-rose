import os
import json
from datetime import datetime

LOG_DIR = os.path.join(os.path.dirname(__file__), "..", "logs")
os.makedirs(LOG_DIR, exist_ok=True)

LOG_FILE = os.path.join(LOG_DIR, "predictions.log")

def log_prediction(country, prediction):
    entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "country": country,
        "prediction": prediction
    }
    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(entry) + "\n")
