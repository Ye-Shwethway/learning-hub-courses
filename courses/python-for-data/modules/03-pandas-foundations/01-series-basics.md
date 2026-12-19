# Pandas `Series`, Labels & Alignment

A Pandas **`Series`** is a 1D labeled array — like a NumPy array paired with meaningful index labels (days, product names, IDs).

```python
import pandas as pd

s = pd.Series({'Mon': 120, 'Tue': 185, 'Wed': 140})
print(s)
print("best:", s.idxmax(), "total:", s.sum(), "avg:", round(float(s.mean()), 2))
```

### Trace

1. `s` pairs labels `Mon`, `Tue`, `Wed` with `120`, `185`, `140`.
2. `s.idxmax()` returns the **label** of the largest value (`'Tue'`), `s.sum()` is `445`, and `s.mean()` is `148.33`.

<!-- page -->

## Label Alignment & `.add(..., fill_value=0)`

When you add two `Series`, Pandas aligns them by **label**, not position. If a label exists in only one `Series`, plain `a + b` produces `NaN`! Use `a.add(b, fill_value=0)` to treat missing labels as `0`:

```python
import pandas as pd

a = pd.Series({'apple': 10, 'pear': 4})
b = pd.Series({'apple': 5, 'mango': 7})
combined = a.add(b, fill_value=0).astype(int)
print(combined.to_dict())
```

### Trace

1. `'apple'` aligns (`10 + 5 = 15`); `'pear'` uses `fill_value=0` in `b` (`4 + 0 = 4`); `'mango'` uses `0` in `a` (`0 + 7 = 7`).
2. `.astype(int).to_dict()` outputs `{'apple': 15, 'mango': 7, 'pear': 4}`.

> **Watch out:** Plain `a + b` turns any label missing from either `Series` into `NaN`! Always use `a.add(b, fill_value=0)` when combining partially overlapping inventories.

<!-- page -->

## Key Points

- `pd.Series(dict)` creates a labeled 1D array with `.sum()`, `.mean()`, and `.idxmax()`.
- Use `a.add(b, fill_value=0)` to sum two `Series` cleanly across non-matching labels.
