# Line & Scatter Plots With Matplotlib

In scripts and automated tests (with no interactive GUI window), always set the headless **`'Agg'`** backend *before* importing `pyplot`, then use the clean object-oriented `fig, ax = plt.subplots()` API:

```python
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

x = np.arange(1, 5)          # [1, 2, 3, 4]
y = x ** 2                   # [1, 4, 9, 16]
fig, ax = plt.subplots()
ax.plot(x, y)
print("lines:", len(ax.lines), "x_data:", ax.lines[0].get_xdata().tolist())
plt.close(fig)
```

### Trace

1. `matplotlib.use('Agg')` selects off-screen image rendering.
2. `ax.plot(x, y)` draws a connected line through `(1,1), (2,4), (3,9), (4,16)` and stores 1 `Line2D` object in `ax.lines`.
3. `ax.scatter(xs, ys)` draws individual unconnected points (stored in `ax.collections`) — ideal for showing correlation between two variables.

> **Watch out:** Never call `plt.show()` in graded exercises — it blocks or fails on headless runners. Return `(fig, ax)` (or save with `fig.savefig(...)`) instead.

<!-- page -->

## Key Points

- Set `matplotlib.use('Agg')` before `import matplotlib.pyplot as plt` for headless scripts.
- Use `fig, ax = plt.subplots()` with `ax.plot(x, y)` for trends and `ax.scatter(x, y)` for point clouds.
