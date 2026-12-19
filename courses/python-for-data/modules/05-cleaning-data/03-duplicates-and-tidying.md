# Deduplicating, Renaming & Resetting Index

After loading and filtering a table, four tidy-up methods leave it clean for downstream analysis:
- **`.drop_duplicates(subset=['order_id'], keep='first')`** removes duplicate IDs while keeping the first occurrence.
- **`.rename(columns={'amt': 'amount'})`** gives cryptic columns clear names.
- **`.drop(columns=['debug'])`** removes unwanted scratch columns.
- **`.reset_index(drop=True)`** renumbers the row index cleanly `0, 1, 2, ...` after rows were dropped.

```python
import pandas as pd

raw = pd.DataFrame({
    'order_id': [101, 101, 102],
    'amt': [25.0, 25.0, 40.0],
    'debug': ['ok', 'dup', 'ok'],
})
print("Before:
", raw)
clean = (
    raw.drop_duplicates(subset=['order_id'], keep='first')
       .rename(columns={'amt': 'amount'})
       .drop(columns=['debug'])
       .reset_index(drop=True)
)
print("After:
", clean)
```

### Trace

1. `Before:` has 3 rows (indices `0, 1, 2`), duplicate `101`, `'amt'`, and `'debug'`.
2. `drop_duplicates` removes row 1 (leaving indices `0, 2`).
3. `rename` changes `'amt'` -> `'amount'`; `drop` removes `'debug'`.
4. `reset_index(drop=True)` renumbers indices cleanly to `0, 1`.

> **Watch out:** Calling `df.reset_index()` **without** `drop=True` inserts the old row numbers as an unwanted new column literally named `'index'`! Always pass `drop=True` unless you need the old index values.

<!-- page -->

## Key Points

- Chain `.drop_duplicates(subset=[...], keep='first')`, `.rename(columns={...})`, `.drop(columns=[...])`, and `.reset_index(drop=True)` for clean, reproducible tidying.
