# Broadcasting Rules (Scalars, Rows & Columns)

**Broadcasting** lets NumPy combine arrays of different shapes without copying data. Compare shapes **from right to left**: two trailing dimensions are compatible when they are **equal** or **one of them is `1`**:
- `(3, 4)` and `(4,)` -> compatible (matches right-most `4`; stretches across all 3 rows).
- `(3, 4)` and `(3, 1)` -> compatible (`1` stretches across all 4 columns).
- `(3, 4)` and `(3,)` -> **incompatible** (`4 != 3`, raises `ValueError`).

```python
import numpy as np

m = np.array([[2.0, 10.0], [4.0, 20.0], [6.0, 30.0]])
col_means = m.mean(axis=0)          # shape (2,) -> [4.0, 20.0]
centered = np.round(m - col_means, 2)
print("col_means:", col_means)
print("centered:
", centered)
```

### Trace

1. `m` has shape `(3, 2)`; `m.mean(axis=0)` averages down each column -> `array([ 4., 20.])` (shape `(2,)`).
2. Subtracting `(2,)` from `(3, 2)` broadcasts `[4., 20.]` across every row -> `[[-2., -10.], [0., 0.], [2., 10.]]`.

<!-- page -->

## Scaling Rows With `.reshape(-1, 1)`

If `row_weights` has shape `(r,)` and `matrix` has shape `(r, c)`, multiplying directly fails when `r != c`. Reshape `row_weights` to `(r, 1)` so its `1` broadcasts across all `c` columns:

```python
import numpy as np

m = np.array([[1, 2, 3], [4, 5, 6]])   # shape (2, 3)
w = np.array([10, 100])                 # shape (2,)
scaled = m * w.reshape(-1, 1)           # (2, 3) * (2, 1)
print(scaled)
```

### Trace

1. `w.reshape(-1, 1)` has shape `(2, 1)`: `[[10], [100]]`.
2. Row 0 multiplies by `10` -> `[10, 20, 30]`; Row 1 multiplies by `100` -> `[400, 500, 600]`.

> **Watch out:** Multiplying `(3, 4)` by `(3,)` raises a broadcasting `ValueError` — always reshape a per-row vector to `(r, 1)`!

<!-- page -->

## Key Points

- Broadcasting aligns shapes from right to left: dimensions match if equal or if one is `1`.
- `matrix - matrix.mean(axis=0)` centers every column via row broadcasting.
- Use `row_weights.reshape(-1, 1)` to broadcast a 1D per-row vector across columns.
