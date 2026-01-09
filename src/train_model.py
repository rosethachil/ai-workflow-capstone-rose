import os
import pickle
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

from data_ingestion import load_transaction_data
from feature_engineering import build_time_series_features


def train():
    df = load_transaction_data()
    ts = build_time_series_features(df)

    features = ["rev_lag_1", "rev_lag_7", "rev_lag_30"]
    X = ts[features]
    y = ts["target_30d"]

    split = int(len(ts) * 0.8)

    X_train, X_test = X.iloc[:split], X.iloc[split:]
    y_train, y_test = y.iloc[:split], y.iloc[split:]

    # Baseline
    baseline_pred = y_train.mean()
    baseline_preds = [baseline_pred] * len(y_test)
    baseline_mae = mean_absolute_error(y_test, baseline_preds)

    # Random Forest
    rf = RandomForestRegressor(
        n_estimators=200,
        random_state=42
    )
    rf.fit(X_train, y_train)
    rf_preds = rf.predict(X_test)
    rf_mae = mean_absolute_error(y_test, rf_preds)

    os.makedirs("models", exist_ok=True)

    with open("models/final_model.pkl", "wb") as f:
        pickle.dump(rf, f)

    with open("models/baseline.pkl", "wb") as f:
        pickle.dump(baseline_pred, f)

    return {
        "baseline_mae": baseline_mae,
        "rf_mae": rf_mae
    }


if __name__ == "__main__":
    metrics = train()
    print(metrics)
