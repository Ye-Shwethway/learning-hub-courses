# Bar Charts & Histograms

Bar charts and histograms look similar, but they answer completely different questions:

## 1. Categorical Bar Chart (`ax.bar`)

Use **`ax.bar(labels, values)`** to compare discrete categories (like departments or branches):

```python
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.bar(['Lab', 'Cardio', 'Dental'], [45, 30, 25])
print("bars:", len(ax.patches), "heights:", [p.get_height() for p in ax.patches])
plt.close(fig)
```

### Trace

1. `ax.bar(...)` creates 3 rectangular `Patch` bars with heights `[45, 30, 25]`.

<!-- page -->

## 2. Distribution Histogram (`ax.hist`)

Use **`ax.hist(values, bins=4)`** to group a continuous numeric variable (such as waiting times in minutes) into equal-width bins and show how many observations fall into each range:

```python
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

waits = [5, 8, 12, 14, 22, 25, 31, 40]
fig, ax = plt.subplots()
counts, edges, patches = ax.hist(waits, bins=4)
print("bin counts:", counts.tolist())
plt.close(fig)
```

### Trace

1. Matplotlib splits `[5, 40]` into 4 equal bins and counts how many wait times land in each bin -> `bin counts: [3.0, 1.0, 2.0, 2.0]`.

> **Watch out:** Do not plot 500 individual continuous measurements with `ax.bar` — use `ax.hist` with a sensible `bins` count to reveal the shape of the distribution!

<!-- page -->

## Key Points

- Use `ax.bar(labels, values)` for discrete categories.
- Use `ax.hist(values, bins=k)` for distributions of continuous numeric values.
