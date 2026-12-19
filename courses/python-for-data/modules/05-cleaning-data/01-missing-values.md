# Spotting & Handling Missing Values (`NaN`)

Real datasets almost always have missing cells (`NaN` / `None`). Start every cleaning pass by counting missing entries per column with **`df.isna().sum()`**:

```python
import pandas as pd

df = pd.DataFrame({
    'dept': ['Lab', None, 'Cardio', 'Lab'],
    'fee': [20.0, 35.0, None, 40.0],
})
print(df)
counts = df.isna().sum()
print("missing:", {col: int(n) for col, n in counts.items() if n > 0})
```

### Trace

1. `df` has 1 missing `'dept'` (row 1) and 1 missing `'fee'` (row 2).
2. `df.isna().sum()` returns `dept: 1, fee: 1` -> prints `missing: {'dept': 1, 'fee': 1}`.

<!-- page -->

## Dropping vs Imputing: `.dropna(subset=[...])` & `.fillna(...)`

- **`df.dropna(subset=['dept'])`** drops only rows where `'dept'` is missing (preserving rows whose `'fee'` can still be imputed!).
- **`out['fee'] = out['fee'].fillna(out['fee'].median())`** fills missing numbers with the median of the remaining valid fees.

```python
import pandas as pd

df = pd.DataFrame({
    'dept': ['Lab', None, 'Cardio', 'Lab'],
    'fee': [20.0, 35.0, None, 40.0],
})
out = df.dropna(subset=['dept']).copy()
out['fee'] = out['fee'].fillna(out['fee'].median())
print(out)
print("rows:", len(out), "total_fee:", float(out['fee'].sum()))
```

### Trace

1. `dropna(subset=['dept'])` removes row 1 (`None, 35.0`), leaving fees `[20.0, NaN, 40.0]`.
2. Median of `[20.0, 40.0]` is `30.0`; `fillna(30.0)` fills row 2 -> fees `[20.0, 30.0, 40.0]`.
3. Output: `rows: 3 total_fee: 90.0`.

> **Watch out:** Calling bare `df.dropna()` with no `subset` drops **every** row that has a missing value in *any* column — often throwing away good rows whose numeric columns could have been filled!

<!-- page -->

## Key Points

- Count missing values per column with `df.isna().sum()`.
- Drop rows missing critical identifiers with `df.dropna(subset=[...])`, and impute numeric gaps with `.fillna(...)`.
