import pandas as pd

def build_time_series_features(df, horizon=30):
    """
    Converts transaction-level data into supervised
    time-series features for revenue forecasting.
    """

    # Aggregate daily revenue
    daily = (
        df.groupby("date", as_index=False)
          .agg(daily_revenue=("total_price", "sum"))
          .sort_values("date")
          .reset_index(drop=True)
    )

    # Lag features
    daily["rev_lag_1"] = daily["daily_revenue"].shift(1)
    daily["rev_lag_7"] = daily["daily_revenue"].shift(7)
    daily["rev_lag_30"] = daily["daily_revenue"].shift(30)

    # Target: next 30 days revenue
    daily["target_30d"] = (
        daily["daily_revenue"]
        .rolling(horizon)
        .sum()
        .shift(-horizon)
    )

    return daily.dropna().reset_index(drop=True)
