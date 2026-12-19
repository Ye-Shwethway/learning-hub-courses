# Line & Scatter Plots with Matplotlib

Matplotlib's object-oriented API (`fig, ax = plt.subplots()`) gives you clean, explicit control over every chart:

```python
import matplotlib
matplotlib.use("Agg")  # headless backend for scripts and servers
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.plot([1, 2, 3, 4], [1, 4, 9, 16], label="Squares")
ax.scatter([1, 2, 3, 4], [2, 5, 10, 17], label="Offset")
```

> **Important:** Never call `plt.show()` in automated scripts or this runner — use `matplotlib.use("Agg")` and save figures to disk with `fig.savefig("chart.png")` instead.
