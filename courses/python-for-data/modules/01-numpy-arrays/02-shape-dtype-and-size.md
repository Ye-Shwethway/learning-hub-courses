# Inspecting `ndim`, `shape`, `size` & `dtype`

Every NumPy array exposes four essential metadata attributes:
- **`arr.ndim`** — number of axes (1 for a vector, 2 for a matrix).
- **`arr.shape`** — tuple of lengths along each axis, e.g. `(3, 5)` for 3 rows and 5 columns.
- **`arr.size`** — total number of elements (`3 * 5 = 15`).
- **`arr.dtype`** — element data type (e.g. `int64`, `float64`).

```python
import numpy as np

arr = np.ones((3, 5), dtype=np.int64)
print("ndim:", arr.ndim, "shape:", arr.shape, "size:", arr.size, "dtype:", arr.dtype)
```

### Trace

1. `np.ones((3, 5), dtype=np.int64)` allocates a 3×5 grid of integer ones.
2. Output: `ndim: 2 shape: (3, 5) size: 15 dtype: int64`.

<!-- page -->

## Converting Element Types With `.astype(...)`

`.astype(np.float64)` returns a **new** array converted to the requested dtype without changing the original array:

```python
import numpy as np

cents = np.array([150, 275, 400])
dollars = cents.astype(np.float64) / 100.0
print("Before:", cents, cents.dtype)
print("After: ", dollars, dollars.dtype)
```

### Trace

1. `Before:` `array([150, 275, 400]) int64`.
2. `.astype(np.float64)` converts to `[150., 275., 400.]`, then `/ 100.0` divides every element.
3. `After:` `array([1.5 , 2.75, 4.  ]) float64`.

> **Watch out:** Converting floats to `int64` via `.astype(np.int64)` **truncates** decimals (`2.9` becomes `2`, not `3`).

<!-- page -->

## Key Points

- Inspect arrays with `.ndim`, `.shape`, `.size`, and `.dtype`.
- Use `.astype(np.float64)` to return a newly cast copy with the target dtype.
