# Ranges & Number Statistics

`range(start, stop, step)` generates a sequence of integers starting at `start`, stepping by `step`, and stopping **strictly before `stop`** (off-by-one rule). Wrap it in `list(...)` to turn it into a concrete list:

```python
print(list(range(1, 5)))
print(list(range(3, 13, 3)))
```

### Trace

1. `range(1, 5)` yields `1, 2, 3, 4` (stops before `5`) -> prints `[1, 2, 3, 4]`.
2. `range(3, 13, 3)` starts at `3`, adds `3` each step (`3, 6, 9, 12`), and stops before `13` -> prints `[3, 6, 9, 12]`.

> **Watch out:** Because `stop` is **exclusive**, to include `limit` itself you must pass `limit + 1`: `list(range(3, limit + 1, 3))`.

<!-- page -->

## Built-In List Statistics: `min()`, `max()`, and `sum()`

Python gives you three instant summary functions for numeric lists:

```python
nums = [4, 1, 9, 6]
stats = (min(nums), max(nums), sum(nums))
print(stats)
```

### Trace

1. `min(nums)` finds `1`; `max(nums)` finds `9`; `sum(nums)` adds `4 + 1 + 9 + 6 = 20`.
2. Prints `(1, 9, 20)`.

<!-- page -->

## Key Points

- `range(start, stop, step)` includes `start` and excludes `stop` (use `limit + 1` to include `limit`).
- Wrap `range(...)` in `list(...)` to build a list of numbers.
- Use `min(nums)`, `max(nums)`, and `sum(nums)` for quick numeric summaries.
