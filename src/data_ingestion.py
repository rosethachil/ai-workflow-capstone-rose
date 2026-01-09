import json
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"

def load_json_folder(folder_path):
    records = []
    for file in folder_path.glob("*.json"):
        with open(file, "r", encoding="utf-8") as f:
            records.extend(json.load(f))
    return pd.DataFrame(records)

def load_transaction_data(use_production=False):
    """
    Loads transaction data.
    - Training data only by default
    - Optional production data
    """
    train_df = load_json_folder(DATA_DIR / "cs-train")

    if use_production:
        prod_df = load_json_folder(DATA_DIR / "cs-production")
        df = pd.concat([train_df, prod_df], ignore_index=True)
    else:
        df = train_df.copy()

    # Normalize column names
    if "StreamID" in df.columns:
        df["stream_id"] = df.get("stream_id").combine_first(df["StreamID"])
        df.drop(columns=["StreamID"], inplace=True)

    if "TimesViewed" in df.columns:
        df["times_viewed"] = df.get("times_viewed").combine_first(df["TimesViewed"])
        df.drop(columns=["TimesViewed"], inplace=True)

    # Create date column
    df["date"] = pd.to_datetime(
        df[["year", "month", "day"]]
    )

    # Ensure revenue
    if "total_price" not in df.columns:
        df["total_price"] = df["price"] * df.get("times_viewed", 1)

    return df

if __name__ == "__main__":
    df = load_transaction_data()
    print("Records:", len(df))
    print(df.head())
