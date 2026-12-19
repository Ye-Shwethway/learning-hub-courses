# 1D & 2D Indexing, Slices, Views vs Copies

For 2D arrays, index with `[row, col]` and slice with `[row_start:row_stop, col_start:col_stop]`:

```python
grid = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
grid[1, 2]       # 6 (row 1, col 2)
grid[:2, 1:]     # [[2, 3], [5, 6]]
```

## Critical Difference From Python Lists: Views!

Slicing a Python `list` makes a copy. Slicing a NumPy array returns a **view** sharing the **same underlying memory buffer** — modifying the slice modifies the original array! Call `.copy()` explicitly whenever you need an independent array.
