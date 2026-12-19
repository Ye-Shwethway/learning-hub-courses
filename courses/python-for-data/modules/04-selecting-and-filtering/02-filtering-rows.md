# Filtering Rows With Conditions, `.isin()` & `.between()`

Filter rows in a DataFrame by passing a boolean mask inside `df[mask]`. Two Pandas helpers make multi-value and range filters super readable:
- **`df['dept'].isin(['Cardio', 'Lab'])`** is `True` for every row whose `'dept'` is in that list.
- **`df['fee'].between(20, 50)`** is `True` when `20 <= fee <= 50` (inclusive on both ends).

Combine masks with **`&`** (AND) or **`|`** (OR) and parentheses around each condition:

```python
import pandas as pd

df = pd.DataFrame({
    'id': [1, 2, 3, 4],
    'dept': ['Lab', 'Lab', 'Dental', 'Cardio'],
    'fee': [30, 80, 40, 25],
    'urgent': [False, True, False, False],
    'wait_mins': [15, 10, 50, 20],
})
matched = df[df['dept'].isin(['Lab', 'Cardio']) & df['fee'].between(20, 50)]
print("matched ids:", matched['id'].tolist())
flagged = df[(df['urgent'] == True) | (df['wait_mins'] >= 45)]
print("flagged count:", len(flagged))
```

### Trace

1. `dept.isin(['Lab', 'Cardio'])` keeps rows `1, 2, 4`; `fee.between(20, 50)` keeps rows `1, 3, 4`.
2. Combining with `&` keeps rows `1` and `4` -> `matched ids: [1, 4]`.
3. `urgent == True` matches row `2`; `wait_mins >= 45` matches row `3` -> `flagged count: 2`.

> **Watch out:** Just like NumPy, writing `and` / `or` instead of `&` / `|` raises a `ValueError`, and omitting parentheses around `(cond1) & (cond2)` breaks operator precedence!

<!-- page -->

## Key Points

- Use `df[col].isin([...])` for membership lists and `df[col].between(low, high)` for inclusive ranges.
- Combine multiple DataFrame conditions with `&` (AND) and `|` (OR) wrapped in parentheses.
