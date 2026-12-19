# Creating NumPy Arrays

A Python `list` holds pointers to arbitrary Python objects scattered in memory. A NumPy `ndarray` stores **homogeneous, typed values in one contiguous block of memory** — making numeric math dramatically faster and far more memory-efficient.

## Common Array Constructors

```python
import numpy as np

a = np.array([10, 20, 30])            # from a Python list
b = np.arange(0, 10, 2)               # [0, 2, 4, 6, 8] (start, stop, step)
c = np.linspace(0.0, 1.0, 5)          # [0.0, 0.25, 0.5, 0.75, 1.0] (inclusive!)
z = np.zeros((2, 3), dtype=np.float64)
o = np.ones((2, 2), dtype=np.int64)
```

Notice the key difference: `np.arange(start, stop, step)` excludes `stop`, while `np.linspace(start, stop, num)` includes both endpoints and divides the interval evenly into `num` points.
