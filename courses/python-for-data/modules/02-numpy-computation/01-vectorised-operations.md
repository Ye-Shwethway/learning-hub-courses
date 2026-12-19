# Vectorised Arithmetic & Universal Functions

Instead of writing Python `for` loops over elements, NumPy applies arithmetic operators and **universal functions (ufuncs)** across entire arrays in compiled C loops:

```python
import numpy as np

prices = np.array([10.0, 20.0, 50.0])
discounted = prices * 0.9            # [9.0, 18.0, 45.0]
roots = np.sqrt(np.array([4, 9, 16])) # [2.0, 3.0, 4.0]
```

Common ufuncs include `np.sqrt`, `np.abs`, `np.round`, `np.clip`, and `np.exp`.
