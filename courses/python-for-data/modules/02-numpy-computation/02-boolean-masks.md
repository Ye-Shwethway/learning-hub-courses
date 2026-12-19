# Boolean Masks, Filtering & `np.where`

Comparing an array produces a **boolean mask** of the same shape:

```python
scores = np.array([45, 72, 88, 60, 95])
passing = scores >= 70           # [False, True, True, False, True]
scores[passing]                  # [72, 88, 95]
```

Combine masks with `&` (and), `|` (or), and `~` (not) — always wrap each comparison in parentheses: `(scores >= 70) & (scores < 90)`.

## Conditional Selection with `np.where`

`np.where(condition, value_if_true, value_if_false)` selects element-by-element without loops.
