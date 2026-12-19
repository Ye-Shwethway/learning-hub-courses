# Inspecting `ndim`, `shape`, `size` & `dtype`

Every NumPy array carries lightweight metadata describing its layout in memory:

```python
import numpy as np

matrix = np.array([[1, 2, 3], [4, 5, 6]], dtype=np.int64)
matrix.ndim   # 2 (number of axes)
matrix.shape  # (2, 3) (rows, columns)
matrix.size   # 6 (total elements)
matrix.dtype  # dtype('int64')
```

## Converting Types Safely with `.astype()`

`.astype(np.float64)` returns a **new** array converted to the requested type without mutating the original. In NumPy 2.x, always use explicit names like `np.float64` or `np.int64` rather than removed legacy aliases.
