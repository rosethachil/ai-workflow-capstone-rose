# Part 2 – Modeling Summary

## Business Objective
Predict the total revenue for the next 30 days to support managerial planning.

## Modeling Approaches Compared
1. Baseline model using historical mean 30-day revenue
2. Random Forest Regressor using lag-based features

## Feature Engineering
- Daily revenue aggregation
- Lag features: 1 day, 7 days, 30 days
- Target: rolling 30-day future revenue

## Evaluation Metric
Mean Absolute Error (MAE)

## Results
- Baseline MAE: {baseline_mae}
- Random Forest MAE: {rf_mae}

The Random Forest model outperformed the baseline, indicating that lag-based temporal features capture meaningful revenue dynamics.

## Selected Model
Random Forest Regressor was selected and retrained on the full dataset for deployment.
