# 1D & 2D Indexing, Slices, Views vs Copies

For a 2D array `m`, index with `[row, col]`:
- `m[1, 1]` fetches row 1, column 1.
- `m[:, 1]` fetches **all rows** of column 1 as a 1D array (call `.tolist()` to print as a clean Python list).
- `m[:2, -2:]` slices the top 2 rows and last 2 columns.

```python
import numpy as np

m = np.array([[10, 20, 30], [40, 50, 60]])
print("center:", m[1, 1])
print("col1:", m[:, 1].tolist())
```

### Trace

1. Row `1` is `[40, 50, 60]`; column `1` of that row is `50` -> `center: 50`.
2. `m[:, 1]` extracts `[20, 50]`; `.tolist()` formats it with commas -> `col1: [20, 50]`.

<!-- page -->

## Critical Difference From Python Lists: Slices Are **Views**!

Unlike Python lists (where `items[1:4]` copies data), a NumPy basic slice returns a **view** sharing the exact same memory buffer. Mutating the slice mutates the original array unless you call **`.copy()`**:

```python
import numpy as np

grid = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
patch = grid[:2, -2:].copy()
patch *= 2
print("patch:
", patch)
print("grid unchanged:
", grid)
```

### Trace

1. `grid[:2, -2:]` selects `[[2, 3], [5, 6]]`; `.copy()` allocates independent memory.
2. `patch *= 2` turns `patch` into `[[4, 6], [10, 12]]`.
3. `grid` stays completely unchanged (`[[1, 2, 3], [4, 5, 6], [7, 8, 9]]`).

> **Watch out:** Without `.copy()`, modifying `sub = arr[1:4]; sub[0] = 999` silently overwrites `arr[1]`! Always call `.copy()` whenever you plan to mutate a slice.

<!-- page -->

## Key Points

- Index 2D arrays with `m[row, col]` and slice ranges with `m[:2, -2:]`.
- NumPy basic slices are **views** sharing memory; call `.copy()` for an independent array.
