# Reshaping, Stacking & Axis Aggregations

## Reshaping & Axis Aggregations (`axis=0` vs `axis=1`)

- `arr.reshape(rows, cols)` rearranges a 1D array into a 2D table (total elements must match!).
- **`axis=0`** collapses **rows** (producing one result per **column**).
- **`axis=1`** collapses **columns** (producing one result per **row**).

```python
import numpy as np

m = np.array([1, 2, 3, 4, 5, 6]).reshape(2, 3)
print("m:
", m)
print("row_sums (axis=1):", m.sum(axis=1).tolist())
print("col_means (axis=0):", np.round(m.mean(axis=0), 2).tolist())
```

### Trace

1. `m` is `[[1, 2, 3], [4, 5, 6]]`.
2. `m.sum(axis=1)` sums across each row -> `[6, 15]`.
3. `m.mean(axis=0)` averages down each column -> `[2.5, 3.5, 4.5]`.

<!-- page -->

## Vertical Stacking (`np.vstack`) & Transpose (`.T`)

`np.vstack([batch_a, batch_b])` stacks 2D arrays with the same number of columns vertically, and `.T` swaps rows and columns:

```python
import numpy as np

a = np.array([[1, 2]])
b = np.array([[3, 4]])
stacked = np.vstack([a, b])
print("stacked:
", stacked)
print("transposed:
", stacked.T)
```

### Trace

1. `stacked` has shape `(2, 2)`: `[[1, 2], [3, 4]]`.
2. `stacked.T` swaps rows and columns -> `[[1, 3], [2, 4]]`.

> **Watch out:** Remember the axis mnemonic: `axis=0` goes **down** columns (one answer per column); `axis=1` goes **across** rows (one answer per row).

<!-- page -->

## Key Points

- `arr.reshape(rows, cols)` changes shape without changing total elements.
- `axis=1` aggregates each row; `axis=0` aggregates each column.
- Use `np.vstack([a, b])` to stack vertically and `.T` to transpose.
