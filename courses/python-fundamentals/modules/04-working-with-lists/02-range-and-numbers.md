# Numerical Lists, `range()` & Aggregates

`range(start, stop, step)` generates integers starting at `start` up to (but **not including**) `stop`:

```python
list(range(1, 6))      # [1, 2, 3, 4, 5]
list(range(2, 11, 2))  # [2, 4, 6, 8, 10]
```

## Quick Statistics

Python includes built-ins for numeric sequences:
- `min(numbers)` — smallest value
- `max(numbers)` — largest value
- `sum(numbers)` — total of all values
