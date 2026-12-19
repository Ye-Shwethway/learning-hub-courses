# The Perceptron & Its Learning Rule

The **perceptron** is the simplest building block of neural networks. Like logistic regression, it computes a linear score `z = w · x + b`. Instead of passing `z` through a smooth sigmoid probability, however, it applies a **hard step function**:

```text
y_hat = 1 if (w · x + b >= 0) else 0
```

When the perceptron sees a labeled example `(x, y)`, it updates its weights with a crisp error-correction rule:

```text
err  = y - y_hat          # either 0, +1, or -1
w[j] = w[j] + lr * err * x[j]
b    = b    + lr * err
```

If the prediction is already right (`y == y_hat`), `err == 0` and nothing changes.

<!-- page -->

## Worked Hand-Trace: One Perceptron Update on a Misclassified Point

Suppose `weights = [-0.5, 0.1]`, `bias = 0.0`, `lr = 0.1`, and we see a misclassified example `x = [1.0, 2.0]` with true label `y = 1`:

1. **Predict before update:**
   ```text
   z = (-0.5)(1.0) + (0.1)(2.0) + 0.0 = -0.5 + 0.2 = -0.3
   y_hat = 0   (since -0.3 < 0)
   ```
2. **Compute error:** `err = y - y_hat = 1 - 0 = +1`.
3. **Update weights and bias:**
   ```text
   w_new[0] = -0.5 + 0.1 * (+1) * 1.0 = -0.4
   w_new[1] =  0.1 + 0.1 * (+1) * 2.0 =  0.3
   b_new    =  0.0 + 0.1 * (+1)       =  0.1
   ```
4. **Re-check on the same point:**
   ```text
   z_new = (-0.4)(1.0) + (0.3)(2.0) + 0.1 = -0.4 + 0.6 + 0.1 = +0.3 >= 0  ->  y_hat = 1!
   ```

The single update nudged the boundary right past the misclassified point!

```python
def perceptron_predict(x, weights, bias):
    z = sum(xi * wi for xi, wi in zip(x, weights)) + bias
    return 1 if z >= 0 else 0

def perceptron_step(x, y, weights, bias, lr=0.1):
    y_hat = perceptron_predict(x, weights, bias)
    err = y - y_hat
    new_w = [w + lr * err * xi for w, xi in zip(weights, x)]
    new_b = bias + lr * err
    return (new_w, new_b)

w_new, b_new = perceptron_step([1.0, 2.0], 1, [-0.5, 0.1], 0.0, lr=0.1)
print([round(v, 2) for v in w_new], round(b_new, 2))  # [-0.4, 0.3] 0.1
print(perceptron_predict([1.0, 2.0], w_new, b_new))   # 1
```

<!-- page -->

## Sign & Mutation Traps

**Watch out:**
- **Reversing the error sign:** In perceptron updates, `err = y - y_hat` is **added** (`w + lr * err * x`). Using `y_hat - y` with `+` pushes the boundary the wrong way!
- **Mutating the caller's `weights` list:** Build a fresh `new_w` list in `perceptron_step` so callers can inspect before and after values cleanly.

## Key Points
- A perceptron outputs a hard `0` or `1` via a step function (`z >= 0`), unlike logistic regression's smooth probability.
- Correct predictions produce `err = 0` and leave weights untouched; mistakes nudge weights toward the right side.
