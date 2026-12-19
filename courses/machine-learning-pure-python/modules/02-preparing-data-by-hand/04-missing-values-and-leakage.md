# Imputing Missing Values & Preventing Data Leakage

Real datasets regularly contain missing entries (`None` in plain Python). Most ML models cannot multiply or average `None`, so we fill missing values (**imputation**) — most commonly with the column's training mean.

Just like scaling, imputation has one iron rule: **always fit on `X_train` only, after splitting.** Fitting any statistic (mean, min, max, std) on the combined dataset before splitting causes **data leakage**: information from the test set sneaks into the training data.

<!-- page -->

## Worked Trace: Wrong Way vs Right Way (Data Leakage)

Suppose a 5-row dataset has one feature column with a missing value in row 3 and an extreme test value in row 4:

- Training rows: `[[10.0], [20.0], [30.0], [None]]`
- Test row: `[[100.0]]`

**Wrong way (fit imputer on all rows BEFORE splitting):**
- Non-`None` values across all 5 rows: `[10.0, 20.0, 30.0, 100.0]`
- Leaked mean: `(10 + 20 + 30 + 100) / 4 = 40.0`
- Training row 3 gets filled with `40.0` — the unseen test outlier `100.0` has already contaminated `X_train`!

**Right way (split FIRST, fit on `X_train` ONLY):**
- Non-`None` values in `X_train`: `[10.0, 20.0, 30.0]`
- Clean train mean: `(10 + 20 + 30) / 3 = 20.0`
- Apply `20.0` to fill any `None` in `X_train` AND any `None` in `X_test`.

```python
def fit_mean_imputer(X_train):
    means = []
    for j in range(len(X_train[0])):
        valid = [row[j] for row in X_train if row[j] is not None]
        means.append(sum(valid) / len(valid) if valid else 0.0)
    return means

def apply_imputer(X, means):
    return [
        [means[j] if v is None else v for j, v in enumerate(row)]
        for row in X
    ]

X_train = [[10.0], [20.0], [30.0], [None]]
X_test = [[100.0], [None]]
means = fit_mean_imputer(X_train)
print(means)                           # [20.0]
print(apply_imputer(X_train, means))   # [[10.0], [20.0], [30.0], [20.0]]
print(apply_imputer(X_test, means))    # [[100.0], [20.0]]
```

<!-- page -->

## Avoiding Silent Pipeline Bugs

**Watch out:**
- **Mutating `X_train` in place:** Always return new row lists in `apply_imputer` so you do not overwrite raw input data unexpectedly.
- **Checking `if v:` instead of `if v is not None:`:** The numeric value `0` or `0.0` is falsy in Python! Writing `if v:` mistakenly treats valid zeros as missing values. Always use `is None` / `is not None`.
- **Fitting preprocessing before `train_test_split`:** Even a harmless-looking `standardise(X)` before splitting leaks the test set's mean and spread into training.

## Key Points
- The golden pipeline order is: **split first -> fit imputer/scaler on `X_train` -> transform `X_train` and `X_test`**.
- Data leakage inflates test scores in development while hiding real-world errors.
- Always check missingness with `v is None` (never `not v`), so legitimate `0.0` values are preserved.
