# Split-Apply-Combine With `groupby()`

`groupby()` answers questions like *"total revenue per department"* or *"average visits per weekday"* in three invisible steps called **Split → Apply → Combine**:

1. **Split** the rows into separate buckets sharing the same key (e.g. `'Lab'`, `'Cardio'`).
2. **Apply** an aggregation (`.sum()`, `.mean()`, `.count()`) inside each bucket.
3. **Combine** the bucket results into a new `Series` indexed by the group key.

```python
import pandas as pd

df = pd.DataFrame({
    'dept': ['Lab', 'Cardio', 'Lab', 'Cardio'],
    'fee': [20.0, 50.0, 30.0, 70.0],
})
print("Before:
", df)
totals = df.groupby('dept')['fee'].sum()
means = df.groupby('dept')['fee'].mean()
print("totals:", {k: round(float(v), 2) for k, v in totals.items()})
print("means: ", {k: round(float(v), 2) for k, v in means.items()})
```

### Trace

1. **Split:** `'Lab'` bucket has fees `[20.0, 30.0]`; `'Cardio'` bucket has `[50.0, 70.0]`.
2. **Apply + Combine:** `.sum()` gives `{'Cardio': 120.0, 'Lab': 50.0}`; `.mean()` gives `{'Cardio': 60.0, 'Lab': 25.0}`.

> **Watch out:** Calling `df.groupby('dept')` by itself returns a lazy `DataFrameGroupBy` object, not a table! You must select a column and apply an aggregation like `['fee'].sum()` or `.agg(...)`.

<!-- page -->

## Key Points

- `df.groupby('key')['value'].sum()` splits by `'key'`, sums `'value'` per group, and combines the results.
- Convert the resulting `Series` cleanly to a Python dict with `{k: round(float(v), 2) for k, v in s.items()}`.
