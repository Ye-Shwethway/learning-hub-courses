# Merging Tables (`merge`) & Stacking (`concat`)

## Joining Related Tables With `pd.merge(...)`

`pd.merge(left, right, on='key', how=...)` combines two DataFrames side-by-side on a shared key column (just like SQL `JOIN`):
- **`how='inner'`** keeps **only** rows whose key exists in both tables.
- **`how='left'`** keeps **every** row from the left table, filling unmatched right-table columns with **`NaN`**.

```python
import pandas as pd

orders = pd.DataFrame({'order_id': [1, 2], 'sku': ['A1', 'B2'], 'qty': [3, 2]})
catalog = pd.DataFrame({'sku': ['A1', 'C3'], 'unit_price': [5.0, 9.0]})

inner = pd.merge(orders, catalog, on='sku', how='inner')
inner['line_total'] = inner['qty'] * inner['unit_price']
left = pd.merge(orders, catalog, on='sku', how='left')
print("inner:
", inner)
print("left:
", left)
```

### Trace

1. `inner` matches only `'A1'` (order 1: `qty=3 * 5.0 = 15.0`); order 2 (`'B2'`) is dropped because `'B2'` is not in `catalog`.
2. `left` keeps **both** orders — order 2 appears with `unit_price = NaN`.

> **Watch out:** If the right table has duplicate keys, `pd.merge` multiplies matching left rows — always check `len(merged)` after merging!

<!-- page -->

## Stacking Same-Schema Tables Vertically With `pd.concat(...)`

When you have monthly files with identical columns (`jan_df`, `feb_df`), stack them vertically with `pd.concat(frames, ignore_index=True)`:

```python
import pandas as pd

jan = pd.DataFrame({'month': ['Jan'], 'rev': [100]})
feb = pd.DataFrame({'month': ['Feb'], 'rev': [140]})
combined = pd.concat([jan, feb], ignore_index=True)
print(combined)
```

### Trace

1. `pd.concat([jan, feb], ignore_index=True)` stacks both rows and assigns a fresh sequential index `0, 1` instead of repeating `0, 0`.

<!-- page -->

## Key Points

- Use `pd.merge(left, right, on='key', how='inner')` for matched rows, and `how='left'` to keep all left rows (unmatched right values become `NaN`).
- Use `pd.concat(frames, ignore_index=True)` to stack DataFrames with matching columns vertically.
