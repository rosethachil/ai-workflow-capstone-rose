import pickle
import pandas as pd

from feature_engineering import build_time_series_features

MODEL_PATH = "models/final_model.pkl"

def load_model():
    with open(MODEL_PATH, "rb") as f:
        return pickle.load(f)

def predict_30d_revenue(df, target_date):
    model = load_model()

    ts = build_time_series_features(df)

    row = ts[ts["date"] == target_date]

    if row.empty:
        raise ValueError("Date not available for prediction")

    X = row[["rev_lag_1", "rev_lag_7", "rev_lag_30"]]
    prediction = model.predict(X)[0]

    return float(prediction)
