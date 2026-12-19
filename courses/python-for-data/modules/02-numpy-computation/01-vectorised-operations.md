# Vectorised Arithmetic & Universal Functions

In NumPy you apply arithmetic (`+`, `-`, `*`, `/`, `**`) and universal functions (`np.sqrt`, `np.round`, `np.sum`, `np.clip`) directly to whole arrays — **no Python `for` loops needed**:

```python
import numpy as np

temps_c = np.array([0.0, 20.0, 37.0])
temps_f = np.round(temps_c * 9 / 5 + 32, 1)
print("C:", temps_c)
print("F:", temps_f)
```

### Trace

1. `temps_c * 9 / 5 + 32` operates on every element simultaneously: `[32.0, 68.0, 98.6]`.
2. `np.round(..., 1)` rounds each value to 1 decimal -> `array([32. , 68. , 98.6])`.

<!-- page -->

## Combining Arrays & Bounding With `np.clip`

Element-wise subtraction `(a - b) ** 2` followed by `np.sqrt(np.sum(...))` computes Euclidean distance in one expression, and `np.clip(scores, 0, 100)` clamps out-of-range values into `[0, 100]`:

```python
import numpy as np

a = np.array([0.0, 0.0])
b = np.array([3.0, 4.0])
dist = round(float(np.sqrt(np.sum((a - b) ** 2))), 2)
print("dist:", dist)
print("clipped:", np.clip(np.array([-5, 50, 120]), 0, 100))
```

### Trace

1. `a - b` is `[-3., -4.]`; squared is `[9., 16.]`; `np.sum` is `25.0`; `np.sqrt(25.0)` is `5.0` -> prints `dist: 5.0`.
2. `np.clip([-5, 50, 120], 0, 100)` clamps `-5` to `0` and `120` to `100` -> `array([  0,  50, 100])`.

> **Watch out:** `np.sum(...)` returns a NumPy scalar (`np.float64`); wrap it in `float(...)` when returning a plain Python float.

<!-- page -->

## Key Points

- Arithmetic operators and ufuncs (`np.sqrt`, `np.round`, `np.sum`, `np.clip`) act element-by-element across entire arrays.
- Use `float(...)` or `int(...)` to convert NumPy scalars to standard Python numbers when needed.
