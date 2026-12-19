# Creating NumPy Arrays

A NumPy `ndarray` stores homogeneous numbers in one contiguous block of memory, making numerical math orders of magnitude faster than Python lists.

## Sequences: `np.arange` vs `np.linspace`

- **`np.arange(start, stop, step)`** steps by a fixed increment and **excludes `stop`** (just like Python's `range`).
- **`np.linspace(start, stop, num)`** generates `num` evenly spaced floats **including both `start` and `stop`**.

```python
import numpy as np

evens = np.arange(2, 12, 2)
grid = np.linspace(0.0, 1.0, 5)
print("evens:", evens)
print("grid: ", grid)
```

### Trace

1. `np.arange(2, 12, 2)` starts at `2`, steps by `2`, stops before `12` -> `array([ 2,  4,  6,  8, 10])`.
2. `np.linspace(0.0, 1.0, 5)` divides `[0.0, 1.0]` into 4 equal gaps (5 points) -> `array([0.  , 0.25, 0.5 , 0.75, 1.  ])`.

<!-- page -->

## Constant Grids: `np.zeros` & `np.ones`

Pass a `(rows, cols)` shape tuple and an optional `dtype` (for example `dtype=np.int64`) to build a 2D grid. You can assign an entire row at once using `[0, :]` (we cover full 2D slicing in lesson 3):

```python
import numpy as np

m = np.zeros((2, 3), dtype=np.int64)
print("Before:
", m)
m[0, :] = 1
print("After:
", m)
```

### Trace

1. `Before:` prints two rows of integer zeros: `[[0 0 0], [0 0 0]]`.
2. `m[0, :] = 1` sets every column in row `0` to `1`.
3. `After:` prints `[[1 1 1], [0 0 0]]`.

> **Watch out:** `np.zeros(2, 3)` raises a `TypeError` — the shape must be wrapped in parentheses as a single tuple: `np.zeros((2, 3))`! Also, `np.zeros` defaults to `float64` unless you pass `dtype=np.int64`.

<!-- page -->

## Key Points

- `np.arange(start, stop, step)` excludes `stop`; `np.linspace(start, stop, num)` includes both endpoints.
- Pass shape as a tuple to `np.zeros((rows, cols), dtype=np.int64)` or `np.ones((rows, cols))`.
- Use `m[0, :] = 1` to fill the top row of a 2D array.
