# One Full Training Step

In Module 04 you computed gradients for a single example `(x, y)`. Real training processes a **batch** of `N` examples `(xs, ys)` in four repeatable steps:

1. **Forward + Loss:** compute `0.5 * (out - y)^2` for each example and average by `1 / N`.
2. **Accumulate Gradients:** run `mlp_backward` on each example and sum `dW1, db1, dW2, db2`.
3. **Average by `N`:** divide every summed gradient by `N = len(xs)` so the effective step size stays consistent whether a batch has 2 rows or 2,000 rows.
4. **Update:** subtract `lr * avg_grad` from every parameter (`W1, b1, W2, b2`).

<!-- page -->

## Worked Hand-Trace: One End-to-End Batch Step (`2 → 2 → 1`)

Take a 2-row batch `xs = [[1.0, 0.0], [0.0, 1.0]]`, `ys = [1.0, 0.0]`, starting weights:
- `W1 = [[0.5, -0.5], [-0.5, 0.5]]` `(2×2)`, `b1 = [0.0, 0.0]` `(2×1)`
- `W2 = [[0.5, -0.5]]` `(1×2)`, `b2 = [0.0]` `(1×1)`, `lr = 1.0`

1. **Forward & initial loss:**
   - Row 0 `[1, 0]` (`y=1`): `h = [0.6225, 0.3775]`, `out = 0.5306`, loss `= 0.1102`
   - Row 1 `[0, 1]` (`y=0`): `h = [0.3775, 0.6225]`, `out = 0.4694`, loss `= 0.1102`
   - **Initial batch loss = `0.110179`**.
2. **Average gradients over `N = 2`:**
   - `avg_dW2 = [[-0.014328, +0.014328]]` `(1×2)`, `avg_db2 = [0.0]`
   - `avg_dW1 = [[-0.006863, +0.006863], [+0.006863, -0.006863]]` `(2×2)`, `avg_db1 = [0.0, 0.0]`
3. **Update (`lr = 1.0`):**
   - `W2` becomes `[[0.514328, -0.514328]]`, `W1[0]` becomes `[0.506863, -0.506863]`.
4. **New batch loss:** **`0.109576`** (strictly lower than `0.110179`!).

```python
import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z)) if z >= 0 else math.exp(z) / (1.0 + math.exp(z))

def mlp_batch_loss(xs, ys, W1, b1, W2, b2):
    total = 0.0
    for x, y in zip(xs, ys):
        h = [sigmoid(sum(w * xi for w, xi in zip(row, x)) + b) for row, b in zip(W1, b1)]
        out = sigmoid(sum(w * hi for w, hi in zip(W2[0], h)) + b2[0])
        total += 0.5 * (out - y) ** 2
    return total / len(xs)

def mlp_train_step(xs, ys, W1, b1, W2, b2, lr):
    n = len(xs)
    gW1 = [[0.0] * len(W1[0]) for _ in W1]
    gb1 = [0.0] * len(b1)
    gW2 = [[0.0] * len(W2[0])]
    gb2 = [0.0]
    for x, y in zip(xs, ys):
        h = [sigmoid(sum(w * xi for w, xi in zip(row, x)) + b) for row, b in zip(W1, b1)]
        out = sigmoid(sum(w * hi for w, hi in zip(W2[0], h)) + b2[0])
        dz2 = (out - y) * out * (1.0 - out)
        gb2[0] += dz2
        for j in range(len(h)):
            gW2[0][j] += dz2 * h[j]
            dz1 = W2[0][j] * dz2 * h[j] * (1.0 - h[j])
            gb1[j] += dz1
            for i in range(len(x)):
                gW1[j][i] += dz1 * x[i]
    nW1 = [[W1[j][i] - lr * gW1[j][i] / n for i in range(len(W1[0]))] for j in range(len(W1))]
    nb1 = [b1[j] - lr * gb1[j] / n for j in range(len(b1))]
    nW2 = [[W2[0][j] - lr * gW2[0][j] / n for j in range(len(W2[0]))]]
    nb2 = [b2[0] - lr * gb2[0] / n]
    return nW1, nb1, nW2, nb2

xs, ys = [[1.0, 0.0], [0.0, 1.0]], [1.0, 0.0]
W1, b1, W2, b2 = [[0.5, -0.5], [-0.5, 0.5]], [0.0, 0.0], [[0.5, -0.5]], [0.0]
l0 = mlp_batch_loss(xs, ys, W1, b1, W2, b2)
W1, b1, W2, b2 = mlp_train_step(xs, ys, W1, b1, W2, b2, lr=1.0)
l1 = mlp_batch_loss(xs, ys, W1, b1, W2, b2)
print(round(l0, 6), round(l1, 6), l1 < l0)  # 0.110179 0.109576 True
```

<!-- page -->

## Batch Averaging & Mutation Traps

**Watch out:**
- **Forgetting `/ len(xs)`:** Summing gradients over 1,000 rows without dividing by `1000` makes your effective learning rate 1,000× larger, instantly destabilizing training.
- **Updating `W1` in place mid-batch:** Always accumulate gradients across the full batch into fresh accumulators (`gW1, gb1, gW2, gb2`) and return new parameter lists so every row in the batch sees the exact same weights.

## Key Points
- One batch training step runs forward → average loss → accumulate backward gradients → divide by `len(batch)` → update parameters.
- Dividing summed gradients by `len(batch)` keeps step sizes independent of batch size.
- Verify that a single step with a sensible `lr` strictly lowers the batch loss.
