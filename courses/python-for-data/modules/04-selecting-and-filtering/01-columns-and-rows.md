# Selecting Columns, `.iloc` & `.loc`

Pandas provides two crystal-clear indexers — never mix them up:
- **`.loc[row_label, col_label]`** selects by **label** (index name and column name).
- **`.iloc[row_pos, col_pos]`** selects by **0-based integer position** (supporting `-1` for the last row/column).

```python
import pandas as pd

df = pd.DataFrame(
    {'item': ['Pen', 'Book', 'Lamp'], 'price': [2, 10, 25]},
    index=['r1', 'r2', 'r3'],
)
print(df)
print("loc r2 item:", df.loc['r2', 'item'])
print("iloc last price:", int(df.iloc[-1, 1]))
```

### Trace

1. `df.loc['r2', 'item']` finds row label `'r2'` and column `'item'` -> `'Book'`.
2. `df.iloc[-1, 1]` finds the last row (`'r3'`) and column position `1` (`'price'`) -> `25`.

<!-- page -->

## Safe Conditional Updates With `df.copy()` + `.loc[mask, col]`

When updating selected rows without mutating the caller's DataFrame, copy first with `out = df.copy()` and assign via `out.loc[mask, col] = ...`:

```python
import pandas as pd

df = pd.DataFrame({'item': ['Pen', 'Book'], 'price': [10.0, 20.0]})
out = df.copy()
out.loc[out['item'] == 'Book', 'price'] = out.loc[out['item'] == 'Book', 'price'] * 0.8
print("Before:
", df)
print("After:
", out)
```

### Trace

1. `out` copies `df` cleanly (`Pen: 10.0, Book: 20.0`).
2. `out.loc[out['item'] == 'Book', 'price']` updates only `'Book'`'s price to `16.0`.
3. `df` remains untouched (`Book: 20.0`).

> **Watch out:** Chained assignment like `out[out['item'] == 'Book']['price'] = 16` fails silently under Pandas 3 Copy-on-Write! Always use single-step `out.loc[mask, 'price'] = ...`.

<!-- page -->

## Key Points

- Use `.loc` for **labels** and `.iloc` for **0-based positions**.
- Always update filtered subsets in one step via `out = df.copy(); out.loc[mask, col] = ...`.
