# The Closed-Form Normal Equation (1D)

For linear regression, MSE is a smooth bowl with a single global minimum. Instead of stepping downhill iteratively with gradient descent, you can set the derivatives to zero and solve for the exact optimal line directly using the **normal equation**.

For a single feature `xs` and targets `ys`:

```text
mean_x    = sum(xs) / n
mean_y    = sum(ys) / n
slope     = sum((x - mean_x) * (y - mean_y)) / sum((x - mean_x)^2)
intercept = mean_y - slope * mean_x
```

No learning rate, no epoch count — one exact pass over the data.

<!-- page -->

## Worked Hand-Trace: Exact Line on 4 Points

Take `xs = [1, 2, 3, 4]` and `ys = [2, 4, 5, 9]`:

1. **Means:** `mean_x = 10 / 4 = 2.5`, `mean_y = 20 / 4 = 5.0`.
2. **Centered products & squares:**

| `x` | `y` | `x - 2.5` | `y - 5.0` | `(x - 2.5)(y - 5.0)` | `(x - 2.5)^2` |
| --- | --- | --- | --- | --- | --- |
| 1 | 2 | `-1.5` | `-3.0` | `+4.5` | `2.25` |
| 2 | 4 | `-0.5` | `-1.0` | `+0.5` | `0.25` |
| 3 | 5 | `+0.5` | `0.0` | `0.0` | `0.25` |
| 4 | 9 | `+1.5` | `+4.0` | `+6.0` | `2.25` |

3. **Totals:** numerator `= 4.5 + 0.5 + 0.0 + 6.0 = 11.0`, denominator `= 2.25 + 0.25 + 0.25 + 2.25 = 5.0`.
4. **Optimal parameters:**
   ```text
   slope     = 11.0 / 5.0 = 2.2
   intercept = 5.0 - 2.2 * 2.5 = -0.5
   ```

```python
def fit_normal_1d(xs, ys):
    n = len(xs)
    mx = sum(xs) / n
    my = sum(ys) / n
    num = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    den = sum((x - mx) ** 2 for x in xs)
    slope = 0.0 if den == 0 else num / den
    intercept = my - slope * mx
    return (slope, intercept)

print(fit_normal_1d([1, 2, 3, 4], [2, 4, 5, 9]))  # (2.2, -0.5)
```

<!-- page -->

## Normal Equation vs Gradient Descent

**Watch out:**
- **Zero variance in `xs`:** If all `x` values are identical, `den == 0`. Guard with `0.0 if den == 0 else num / den` so the intercept falls back to `mean_y`.
- **High-dimensional datasets:** In multiple regression with `d` features, the normal equation requires inverting a `d x d` matrix (`O(d^3)` work). With 50,000 features that inversion is prohibitively slow, whereas gradient descent scales linearly with `d`.

## Key Points
- The 1D normal equation computes the exact MSE-minimizing `(slope, intercept)` directly with no learning rate.
- Use the normal equation when feature count `d` is small; use gradient descent when `d` is large.
- Always guard `den == 0` when all `x` values are identical.
