# Building & Inspecting `DataFrame`s

A `DataFrame` is a 2D labelled table where each column is a `Series`. You can construct one from a dict of columns or a list of row dicts:

```python
import pandas as pd

df = pd.DataFrame([
    {"item": "Coffee", "units": 12, "price": 3.5},
    {"item": "Tea", "units": 8, "price": 2.5},
])
```

First-pass inspection tools:
- `df.shape` — `(num_rows, num_cols)`
- `df.columns` — column names
- `df.head(n)` — first `n` rows
- `df.info()` — column types and non-null counts
- `df.describe()` — count, mean, std, min, quartiles, max for numeric columns
