# Imputing Missing Values & Preventing Data Leakage

When a feature has `None` entries, you can either drop incomplete rows or **impute** missing values with a statistic (such as the column mean or median).

## The Golden Rule Against Data Leakage

**Fit every imputer and scaler on `X_train` ONLY**, then apply those exact fitted numbers to `X_test`. If you compute the mean or min/max across the combined train + test data, information from the test set leaks into training — invalidating your evaluation.
