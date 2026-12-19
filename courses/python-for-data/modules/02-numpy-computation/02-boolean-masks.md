# Boolean Masks, Filtering & `np.where`

Comparing an array produces a **boolean mask** of `True`/`False` values that can filter the array directly. Combine two masks with **`&`** (element-wise AND) or **`|`** (element-wise OR), wrapping each comparison in parentheses:

```python
import numpy as np

vals = np.array([5, 12, 18, 25, 30])
mask = (vals >= 10) & (vals <= 25)
print("mask:    ", mask)
print("filtered:", vals[mask])
```

### Trace

1. `vals >= 10` is `[False, True, True, True, True]`; `vals <= 25` is `[True, True, True, True, False]`.
2. Combining with `&` gives `mask = [False, True, True, True, False]`.
3. `vals[mask]` keeps only the `True` positions -> `array([12, 18, 25])`.

> **Watch out:** Never write `(a > 0) and (a < 10)` on a NumPy array — Python's `and` expects a single boolean and raises `ValueError: The truth value of an array ... is ambiguous`. Always use `&` / `|` with parentheses!

<!-- page -->

## Conditional Selection With `np.where`

`np.where(condition, value_if_true, value_if_false)` chooses element-by-element across an array (call `.tolist()` to convert to a plain Python list):

```python
import numpy as np

scores = np.array([45, 60, 88])
labels = np.where(scores >= 60, 'pass', 'retry').tolist()
print(labels)
```

### Trace

1. `scores >= 60` is `[False, True, True]`.
2. `np.where` picks `'retry'` for `45` and `'pass'` for `60` and `88` -> `['retry', 'pass', 'pass']`.

<!-- page -->

## Key Points

- Filter arrays with boolean masks: `vals[(vals >= low) & (vals <= high)]`.
- Always use `&` / `|` with parentheses (never Python `and` / `or`) on NumPy arrays.
- Use `np.where(cond, a, b)` for vectorised if/else labeling.
