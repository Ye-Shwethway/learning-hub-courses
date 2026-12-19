# MSE for Networks

A **loss function** turns a vector of network predictions `preds` and targets `targets` (both length `n`) into a single number measuring how wrong the network is. For regression, **Mean Squared Error (MSE)** and its derivative with respect to each prediction `p_i` are:

```text
mse_loss = (1 / n) * sum( (p_i - y_i)^2 )
dL/dp_i  = (2 / n) * (p_i - y_i)
```

Because errors are squared, a prediction off by `3.0` contributes `3^2 = 9` times as much squared error as a prediction off by `1.0`.

<!-- page -->

## Worked Hand-Trace: MSE, Gradient & Weight Nudge

Take `preds = [1.0, 3.0, 5.0]` and `targets = [2.0, 2.0, 2.0]` (`n = 3`):

| `p_i` | `y_i` | `p_i - y_i` | `(p_i - y_i)^2` | `dL/dp_i = (2/3)*(p_i - y_i)` |
| --- | --- | --- | --- | --- |
| `1.0` | `2.0` | `-1.0` | `1.0` | `-0.6667` |
| `3.0` | `2.0` | `+1.0` | `1.0` | `+0.6667` |
| `5.0` | `2.0` | `+3.0` | `9.0` | `+2.0000` |

- `mse_loss = (1.0 + 1.0 + 9.0) / 3 = 11.0 / 3 = 3.6667`.
- Notice the error of `+3.0` creates a squared term of `9.0` (9× larger than `1.0`).

Now nudge a 1-weight model `pred = w * x` on `xs = [1.0, 2.0]`, `ys = [2.0, 4.0]` from `w = 1.5` by `dw = +0.2`:
- Before (`w = 1.5`): preds `[1.5, 3.0]` → `loss_before = (0.25 + 1.0) / 2 = 0.6250`.
- After (`w = 1.7`): preds `[1.7, 3.4]` → `loss_after = (0.09 + 0.36) / 2 = 0.2250` (`improved = True`).

```python
def mse_loss(preds, targets):
    return sum((p - y) ** 2 for p, y in zip(preds, targets)) / len(preds)

def mse_grad(preds, targets):
    n = len(preds)
    return [2.0 * (p - y) / n for p, y in zip(preds, targets)]

def nudge_improves_mse(xs, ys, w, dw):
    before = mse_loss([w * x for x in xs], ys)
    after = mse_loss([(w + dw) * x for x in xs], ys)
    return before, after, after < before

print(round(mse_loss([1.0, 3.0, 5.0], [2.0, 2.0, 2.0]), 4))  # 3.6667
print(nudge_improves_mse([1.0, 2.0], [2.0, 4.0], 1.5, 0.2))  # (0.625, 0.225, True)
```

<!-- page -->

## Sign & Factor Traps in MSE Gradients

**Watch out:**
- **Flipping `(p - y)` to `(y - p)`:** The derivative of `(p - y)^2` with respect to `p` is `+2*(p - y)/n`. Flipping the sign makes gradient descent climb *uphill* instead of downhill.
- **Outlier sensitivity:** Because MSE squares errors, a single corrupted target off by `100` adds `10,000` to the sum and dominates the entire gradient.

## Key Points
- `mse_loss` averages `(p_i - y_i)^2`; an error 3× larger produces a 9× larger squared penalty.
- `mse_grad` returns `[2*(p - y)/n]`, giving the exact direction to push each prediction.
- Nudging a parameter in the opposite direction of its gradient lowers the loss.
