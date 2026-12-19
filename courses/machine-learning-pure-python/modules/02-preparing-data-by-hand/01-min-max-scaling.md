# Min-Max Scaling (0 to 1) by Hand

Raw features often live on wildly different scales — for example, `rooms` from `1` to `5` alongside `sqft` from `500` to `4000`. Algorithms that rely on distances or gradient steps let the largest-scale column dominate unless we rescale features onto a comparable range.

**Min-max scaling** maps a column linearly into `[0.0, 1.0]`:

```text
x_scaled = (x - col_min) / (col_max - col_min)
```

In a real pipeline, you split scaling into two steps:
1. **`fit_min_max(X_train)`:** compute `(col_min, col_max)` for each column using **only** `X_train`.
2. **`transform_min_max(X, bounds)`:** apply those saved bounds to `X_train` and later to `X_test`.

<!-- page -->

## Worked Trace: Fit on Train, Transform Train & Test

Take a 4-point training column `[10, 20, 30, 50]`:

- `col_min = 10`, `col_max = 50`, `span = 50 - 10 = 40`.

| Raw `x` | Formula `(x - 10) / 40` | Scaled value |
| --- | --- | --- |
| 10 | `(10 - 10) / 40` | `0.000` |
| 20 | `(20 - 10) / 40` | `0.250` |
| 30 | `(30 - 10) / 40` | `0.500` |
| 50 | `(50 - 10) / 40` | `1.000` |

Now transform two unseen test values using the **same** bounds `(10, 50)`:
- `x = 25` -> `(25 - 10) / 40 = 0.375`
- `x = 60` -> `(60 - 10) / 40 = 1.250` (test values above `col_max` can exceed `1.0` — that is expected and avoids peeking at test bounds).

```python
def min_max_scale(values):
    if not values:
        return []
    lo, hi = min(values), max(values)
    span = hi - lo
    if span == 0:
        return [0.0 for _ in values]
    return [(v - lo) / span for v in values]

def fit_min_max(X_train):
    n_cols = len(X_train[0])
    bounds = []
    for j in range(n_cols):
        col = [row[j] for row in X_train]
        bounds.append((min(col), max(col)))
    return bounds

def transform_min_max(X, bounds):
    out = []
    for row in X:
        out.append([
            0.0 if hi == lo else (v - lo) / (hi - lo)
            for v, (lo, hi) in zip(row, bounds)
        ])
    return out

X_train = [[10], [20], [30], [50]]
bounds = fit_min_max(X_train)
print(transform_min_max(X_train, bounds))     # [[0.0], [0.25], [0.5], [1.0]]
print(transform_min_max([[25], [60]], bounds))  # [[0.375], [1.25]]
```

<!-- page -->

## Edge Cases to Handle

**Watch out:**
- **Constant columns (`col_max == col_min`):** Dividing by `hi - lo = 0` crashes with `ZeroDivisionError`. Return `0.0` for every entry in a constant column.
- **Extreme outliers:** A single value `1000x` larger than the rest stretches `col_max - col_min`, squashing all normal points into a tiny sliver near `0.0`. When outliers exist, prefer standardisation (next lesson).

## Key Points
- Min-max scaling rescales a non-constant training column to `[0.0, 1.0]` via `(x - min) / (max - min)`.
- Always separate `fit_min_max(X_train)` from `transform_min_max(X, bounds)` so test bounds never leak into training.
- Guard `hi == lo` by returning `0.0` instead of dividing by zero.
