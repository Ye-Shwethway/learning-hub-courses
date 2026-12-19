# Log Loss & Training Logistic Regression

Why not train logistic regression with MSE? With sigmoid inside MSE, the cost surface becomes non-convex and flat when predictions are confidently wrong. Instead, we minimize **binary cross-entropy (log loss)**:

```text
loss_i = -(y_i * log(p_i) + (1 - y_i) * log(1 - p_i))
log_loss = (1 / n) * sum(loss_i)
```

Notice the punishment for confident mistakes: if `y = 1` and `p = 0.001`, then `-log(0.001) = 6.9078`, creating a huge gradient that pushes weights back toward the truth.

The batch gradient of log loss has the remarkably clean form:

```text
grad_w[j] = (1 / n) * sum( (p_i - y_i) * x_{i,j} )
grad_b    = (1 / n) * sum(  p_i - y_i )
```

<!-- page -->

## Worked Hand-Trace: One Full Logistic GD Step

Take 4 points `X = [[-2], [-1], [1], [2]]`, `y = [0, 0, 1, 1]`, starting from `w = [0.0]`, `b = 0.0`, with `lr = 0.5` (`n = 4`):

1. **Initial predictions & errors (`z = 0.0` -> `p = 0.5` for all rows):**

| `x_i` | `y_i` | `p_i` | `p_i - y_i` | `(p_i - y_i) * x_i` | `loss_i` |
| --- | --- | --- | --- | --- | --- |
| -2 | 0 | `0.5` | `+0.5` | `-1.0` | `0.6931` |
| -1 | 0 | `0.5` | `+0.5` | `-0.5` | `0.6931` |
| +1 | 1 | `0.5` | `-0.5` | `-0.5` | `0.6931` |
| +2 | 1 | `0.5` | `-0.5` | `-1.0` | `0.6931` |

Initial log loss: `0.6931`.

2. **Gradients:**
   ```text
   grad_w = (-1.0 - 0.5 - 0.5 - 1.0) / 4 = -3.0 / 4 = -0.75
   grad_b = (+0.5 + 0.5 - 0.5 - 0.5) / 4 =  0.0 / 4 =  0.00
   ```
3. **Updated parameters (`lr = 0.5`):**
   ```text
   w_new = 0.0 - 0.5 * (-0.75) = 0.375
   b_new = 0.0 - 0.5 * 0.00    = 0.000
   ```
4. **Check new log loss:** New probabilities `[0.3208, 0.4073, 0.5927, 0.6792]` -> log loss drops from **`0.6931`** to **`0.4550`** in one step!

```python
import math

def sigmoid(z):
    if z >= 0:
        return 1.0 / (1.0 + math.exp(-z))
    ez = math.exp(z)
    return ez / (1.0 + ez)

def log_loss(y_true, probs, eps=1e-12):
    total = 0.0
    for y, p in zip(y_true, probs):
        p = min(max(p, eps), 1.0 - eps)
        total += -(y * math.log(p) + (1 - y) * math.log(1.0 - p))
    return total / len(y_true)

def fit_logistic(X, y, lr=0.2, epochs=400):
    n, d = len(X), len(X[0])
    weights = [0.0] * d
    bias = 0.0
    for _ in range(epochs):
        grad_w = [0.0] * d
        grad_b = 0.0
        for x, yi in zip(X, y):
            p = sigmoid(sum(xi * wi for xi, wi in zip(x, weights)) + bias)
            err = p - yi
            for j in range(d):
                grad_w[j] += err * x[j]
            grad_b += err
        for j in range(d):
            weights[j] -= lr * (grad_w[j] / n)
        bias -= lr * (grad_b / n)
    return (weights, bias)

X, y = [[-2], [-1], [1], [2]], [0, 0, 1, 1]
w1, b1 = fit_logistic(X, y, lr=0.5, epochs=1)
print(w1, b1)  # [0.375] 0.0
probs1 = [sigmoid(x[0] * w1[0] + b1) for x in X]
print(round(log_loss(y, probs1), 4))  # 0.455
```

<!-- page -->

## Clamping `log` & Avoiding `ValueError`

**Watch out:**
- **`math.log(0.0)` crashes:** If `p` ever rounds to `0.0` or `1.0`, `math.log(0.0)` raises `ValueError: math domain error`. Always clamp `p = min(max(p, eps), 1.0 - eps)` with `eps = 1e-12` before calling `math.log`.
- **Missing the `1 / n` factor:** Without dividing the summed gradients by `n`, the effective learning rate grows with dataset size and can cause overflow.

## Key Points
- Log loss penalizes confident wrong predictions severely (`-ln(0.001) ≈ 6.91`).
- Always clamp probabilities to `[eps, 1 - eps]` before taking `math.log`.
- Each logistic GD step averages `(p - y) * x_j` across all `n` rows and steps opposite the gradient.
