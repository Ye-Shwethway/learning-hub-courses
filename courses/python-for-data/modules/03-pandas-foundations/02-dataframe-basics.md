# Building & Inspecting DataFrames

A **`DataFrame`** is a 2D labeled table where each column is a `Series`. You can build one directly from a list of row dicts and add computed columns with vectorised column math:

```python
import pandas as pd

records = [
    {'item': 'Tea', 'units': 4, 'price': 2.5},
    {'item': 'Cake', 'units': 2, 'price': 5.0},
]
df = pd.DataFrame(records)
df['revenue'] = df['units'] * df['price']
print(df)
print("shape:", df.shape, "total:", float(df['revenue'].sum()))
```

### Trace

1. `df` starts with 2 rows and 3 columns (`item`, `units`, `price`).
2. `df['revenue'] = df['units'] * df['price']` adds a 4th column (`[10.0, 10.0]`), making `df.shape == (2, 4)`.
3. `df['revenue'].sum()` equals `20.0`.

<!-- page -->

## Quick Summaries: `.describe()` & Column Aggregations

Call `df.describe()` for a multi-stat overview of every numeric column, or call `.count()`, `.min()`, `.max()`, and `.mean()` on a single column `df[col]` (all automatically ignore `NaN`):

```python
import pandas as pd

df = pd.DataFrame({'score': [10.0, 20.0, 30.0]})
print("count:", int(df['score'].count()), "mean:", float(df['score'].mean()))
```

### Trace

1. `df['score'].count()` counts non-null entries (`3`); `.mean()` returns `20.0`.

<!-- page -->

## Key Points

- Build tables with `pd.DataFrame(list_of_dicts)` and inspect `df.shape`, `df.columns`, and `df.describe()`.
- Add derived columns directly: `df['revenue'] = df['units'] * df['price']`.
