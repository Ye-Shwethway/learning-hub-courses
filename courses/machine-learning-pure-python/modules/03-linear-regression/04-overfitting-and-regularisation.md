# Polynomial Features, Overfitting & Ridge Penalty

A straight line cannot bend to fit curved data (that is **underfitting**). You can let a linear model fit curves by creating **polynomial features** `[x, x^2, ..., x^degree]` from a single input `x`.

However, cranking `degree` too high lets the curve wiggle through every noisy training point. The training error drops near zero while unseen test error shoots up — classic **overfitting**.

**Ridge regularisation (L2 penalty)** tames overfitting by adding `alpha * sum(w_j^2)` to the cost. In gradient descent, that simply adds `2 * alpha * w[j]` to each weight's gradient:

```text
grad_w[j] = mse_grad_w[j] + 2 * alpha * w[j]
```

Large weights now pay a penalty, pulling them toward zero unless the data strongly justifies them.

<!-- page -->

## Worked Hand-Trace: Polynomial Features & Ridge Shrinkage

1. **Polynomial expansion** of `xs = [1, 2, 3]` with `degree = 3`:
   - `x = 1` -> `[1, 1, 1]`
   - `x = 2` -> `[2, 4, 8]`
   - `x = 3` -> `[3, 9, 27]`
2. **Effect of Ridge `alpha` on `X = [[1], [2], [3], [4]]`, `y = [3, 5, 7, 9]`:**
   - With `alpha = 0.0` (no penalty), 300 steps of GD (`lr=0.05`) converge to `w = [2.000], b = 1.000`.
   - With `alpha = 1.0`, the penalty term `2 * 1.0 * w[0]` pulls the slope down to `w = [1.112], b = 3.22` — smaller weight magnitude, less sensitivity to noisy inputs!

```python
def poly_features(xs, degree):
    return [[x ** p for p in range(1, degree + 1)] for x in xs]

def fit_ridge_gd(X, y, alpha=1.0, lr=0.05, epochs=300):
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
            weights[j] -= lr * ((2.0 / n) * grad_w[j] + 2.0 * alpha * weights[j])
        bias -= lr * (2.0 / n) * grad_b
    return (weights, bias)

print(poly_features([1, 2, 3], 3))  # [[1, 1, 1], [2, 4, 8], [3, 9, 27]]
X, y = [[1], [2], [3], [4]], [3, 5, 7, 9]
w0, b0 = fit_ridge_gd(X, y, alpha=0.0)
w1, b1 = fit_ridge_gd(X, y, alpha=1.0)
print(round(w0[0], 3), round(w1[0], 3))  # 2.001 1.112
```

<!-- page -->

## Regularisation Traps

**Watch out:**
- **Penalizing the bias term:** Never add `2 * alpha * bias` to `grad_b`. Shrinking the bias forces predictions toward `0` even when the average target `y` is `500`.
- **Unscaled polynomial powers:** `x = 10` becomes `x^4 = 10000`, which can make gradient descent diverge unless you scale polynomial columns before fitting.

## Key Points
- Polynomial features let linear models fit non-linear curves, but high degrees risk overfitting.
- Overfitting shows up as very low training error paired with much higher test error.
- Ridge regularisation adds `2 * alpha * w[j]` to weight gradients (never to `bias`), shrinking large weights to improve generalization.
