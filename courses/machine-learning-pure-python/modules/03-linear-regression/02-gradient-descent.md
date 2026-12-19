# Batch Gradient Descent by Hand

Once you can measure MSE cost, how do you automatically adjust `weights` and `bias` to make the cost smaller? **Batch gradient descent** computes the slope (gradient) of MSE with respect to every weight and the bias, then takes a small step **downhill**:

```text
grad_w[j] = (2 / n) * sum( (y_hat_i - y_i) * x_{i,j} )
grad_b    = (2 / n) * sum(  y_hat_i - y_i )

w[j] = w[j] - lr * grad_w[j]
b    = b    - lr * grad_b
```

The multiplier `lr` is the **learning rate** — it controls how big each downhill step is.

<!-- page -->

## Worked Hand-Trace: One Full Gradient-Descent Step

Let's trace **one complete epoch** on `X = [[1], [2], [3], [4]]`, `y = [3, 5, 7, 9]` starting from `w = [0.0]`, `b = 0.0` with `lr = 0.05` (`n = 4`):

1. **Predictions & errors at `(w=0.0, b=0.0)`:**

| `x_i` | `y_i` | `y_hat_i` | Error `e_i = y_hat_i - y_i` | `e_i * x_i` |
| --- | --- | --- | --- | --- |
| 1 | 3 | `0.0` | `-3.0` | `-3.0` |
| 2 | 5 | `0.0` | `-5.0` | `-10.0` |
| 3 | 7 | `0.0` | `-7.0` | `-21.0` |
| 4 | 9 | `0.0` | `-9.0` | `-36.0` |

Initial MSE: `(9 + 25 + 49 + 81) / 4 = 164 / 4 = 41.0`.

2. **Gradients (`2 / n = 0.5`):**
   ```text
   grad_w = 0.5 * (-3 - 10 - 21 - 36) = 0.5 * (-70.0) = -35.0
   grad_b = 0.5 * (-3 - 5 - 7 - 9)    = 0.5 * (-24.0) = -12.0
   ```
3. **Parameter update (`lr = 0.05`):**
   ```text
   w_new = 0.0 - 0.05 * (-35.0) = 1.75
   b_new = 0.0 - 0.05 * (-12.0) = 0.60
   ```
4. **Check new MSE:** Predictions become `[2.35, 4.10, 5.85, 7.60]` -> errors `[-0.65, -0.90, -1.15, -1.40]` -> MSE drops from **`41.0`** to **`1.1288`** in a single step! After 300 steps, `w` converges to `2.0` and `b` to `1.0`.

```python
def fit_gd(X, y, lr=0.05, epochs=300):
    n, d = len(X), len(X[0])
    weights = [0.0] * d
    bias = 0.0
    for _ in range(epochs):
        grad_w = [0.0] * d
        grad_b = 0.0
        for x, yi in zip(X, y):
            err = sum(xi * wi for xi, wi in zip(x, weights)) + bias - yi
            for j in range(d):
                grad_w[j] += err * x[j]
            grad_b += err
        for j in range(d):
            weights[j] -= lr * (2.0 / n) * grad_w[j]
        bias -= lr * (2.0 / n) * grad_b
    return (weights, bias)

X = [[1], [2], [3], [4]]
y = [3, 5, 7, 9]
print(fit_gd(X, y, lr=0.05, epochs=1))    # ([1.75], 0.6)
w, b = fit_gd(X, y, lr=0.05, epochs=300)
print(round(w[0], 3), round(b, 3))        # 2.001 0.997
```

<!-- page -->

## Learning Rate & Update Traps

**Watch out:**
- **Learning rate too large:** If `lr` is too big (for example `lr = 0.5` on this dataset), the weights leap over the bottom of the cost valley and oscillate upward until numbers explode to `inf` or `nan`.
- **Updating weights inside the row loop:** Batch gradient descent accumulates `grad_w` and `grad_b` across **all `n` rows first**, then updates `weights` and `bias` once per epoch.

## Key Points
- Each batch GD epoch computes predictions -> errors -> averaged gradients -> downhill parameter update.
- `lr` (learning rate) must be small enough to stay stable yet large enough to make steady progress.
- Scaling features before gradient descent keeps step sizes well-behaved across columns.
