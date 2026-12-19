# Broadcasting Rules (Scalars, Rows & Columns)

**Broadcasting** lets NumPy combine arrays of different shapes without copying data unnecessarily. Comparing shapes **from right to left**, two dimensions are compatible when they are equal or one of them is `1`:

```python
matrix = np.array([[10, 20, 30], [40, 50, 60]])  # shape (2, 3)
row_offset = np.array([1, 2, 3])                 # shape (3,)  -> broadcasts across rows
col_scale = np.array([[2], [10]])                # shape (2,1) -> broadcasts across cols
```

Adding a `(2, 3)` array and a `(3,)` array succeeds; adding a `(2, 3)` array and a `(2,)` array raises `ValueError` unless you reshape the `(2,)` vector to `(2, 1)` (e.g. `v[:, np.newaxis]` or `v.reshape(-1, 1)`).
