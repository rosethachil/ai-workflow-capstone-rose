import json
import pandas as pd
from pathlib import Path

# Absolute project root
PROJECT_ROOT = Path(__file__).resolve().parents[1]
LOG_FILE = PROJECT_ROOT / "logs" / "predictions.log"

def load_logs():
    records = []
    with open(LOG_FILE, "r") as f:
        for line in f:
            records.append(json.loads(line))
    return pd.DataFrame(records)

def analyze():
    df = load_logs()
    print("Loaded log records:", len(df))
    print(df.head())

    print("\nAverage predicted revenue:")
    print(df["prediction"].mean())

if __name__ == "__main__":
    analyze()
