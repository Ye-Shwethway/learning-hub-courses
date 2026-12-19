# Cross-Entropy

For classification, MSE flattens out when a sigmoid neuron is confidently wrong. **Cross-entropy** measures probability surprise using `-log(p)` — punishing confident mistakes exponentially harder:

- **Binary cross-entropy (mean over `n` pairs):**
  ```text
  BCE = -(1 / n) * sum( y_i * log(p_i) + (1 - y_i) * log(1 - p_i) )
  ```
- **Categorical cross-entropy (one sample, one-hot target `y` of length `K`):**
  ```text
  CCE = -sum( y_k * log(p_k) ) = -log(p_true_class)
  ```

<!-- page -->

## Worked Hand-Trace: Cross-Entropy as `p → 0`

Take a 3-class example with one-hot target `one_hot = [0, 1, 0]` (true class is index `1`). Because `y_0 = 0` and `y_2 = 0`, only class `1`'s probability `p_1` survives: `CCE = -math.log(p_1)`.

Watch what happens to `-math.log(p_1)` as the model assigns smaller and smaller probability to the true class:

| Predicted `probs` | `p_1` (true class) | `CCE = -math.log(p_1)` |
| --- | --- | --- |
| `[0.05, 0.90, 0.05]` | `0.90` | `0.1054` (confident & right) |
| `[0.25, 0.50, 0.25]` | `0.50` | `0.6931` (uncertain) |
| `[0.45, 0.10, 0.45]` | `0.10` | `2.3026` (wrong) |
| `[0.50, 0.001, 0.499]` | `0.001` | `6.9078` (confidently wrong!) |
| `[0.50, 0.0, 0.50]` (clamped to `1e-12`) | `1e-12` | `27.6310` (clamped ceiling) |

```python
import math

def binary_cross_entropy(preds, targets, eps=1e-12):
    total = 0.0
    for p, y in zip(preds, targets):
        pc = min(max(p, eps), 1.0 - eps)
        total += -(y * math.log(pc) + (1.0 - y) * math.log(1.0 - pc))
    return total / len(preds)

def categorical_cross_entropy(probs, one_hot, eps=1e-12):
    return -sum(y * math.log(min(max(p, eps), 1.0 - eps)) for p, y in zip(probs, one_hot))

for p1 in (0.9, 0.5, 0.1, 0.001, 0.0):
    print(p1, round(categorical_cross_entropy([0.0, p1, 1.0 - p1], [0, 1, 0]), 4))
```

<!-- page -->

## The `log(0)` Crash & Epsilon Clamping

**Watch out:**
- **Cross-entropy `log(0)`:** If a network outputs `p = 0.0` for the true class (or `p = 1.0` for class `0` in BCE), `math.log(0.0)` immediately crashes with `ValueError: math domain error`! Clamping every probability into `[eps, 1.0 - eps]` with `eps = 1e-12` keeps `math.log` safe and caps the penalty at `-log(1e-12) = 27.6310` while leaving normal probabilities untouched.

## Key Points
- Cross-entropy penalizes confident wrong predictions via `-log(p_true)`, growing toward `+inf` as `p_true → 0`.
- Always clamp probabilities into `[eps, 1.0 - eps]` before calling `math.log` to prevent `ValueError`.
- Binary cross-entropy handles two-class probabilities; categorical cross-entropy pairs with one-hot targets and softmax.
