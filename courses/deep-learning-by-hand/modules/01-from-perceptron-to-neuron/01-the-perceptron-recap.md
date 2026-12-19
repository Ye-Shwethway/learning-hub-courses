# The Perceptron Recap

Every neural network starts with one elementary unit: the **perceptron**. Given an input vector `x` of shape `(2×1)`, a weight row `w` of shape `(1×2)`, and a scalar bias `b`, it computes a weighted sum (dot product `(1×2)·(2×1) → (1×1)`) and passes it through a hard threshold:

```text
z = w_0 * x_0 + w_1 * x_1 + b
y_hat = 1 if z >= 0.0 else 0
```

That single equation draws one straight decision boundary across the input space.

<!-- page -->

## Worked Hand-Trace: Perceptron on Logical AND

Take `weights = [1.0, 1.0]` `(1×2)` and `bias = -1.5` on the 4 AND inputs:

| Input `x` `(2×1)` | `z = 1.0*x_0 + 1.0*x_1 - 1.5` | Output `y_hat` (`z >= 0.0`) | Target `y` | Match? |
| --- | --- | --- | --- | --- |
| `[0, 0]` | `-1.5` | `0` | `0` | Yes |
| `[0, 1]` | `-0.5` | `0` | `0` | Yes |
| `[1, 0]` | `-0.5` | `0` | `0` | Yes |
| `[1, 1]` | `+0.5` | `1` | `1` | Yes |

All 4 match, so `perceptron_accuracy` is `4 / 4 = 1.0`.

```python
def perceptron(x, weights, bias):
    z = sum(w * xi for w, xi in zip(weights, x)) + bias
    return 1 if z >= 0.0 else 0

def perceptron_accuracy(xs, ys, weights, bias):
    hits = sum(1 for x, y in zip(xs, ys) if perceptron(x, weights, bias) == y)
    return hits / len(ys)

xs = [[0, 0], [0, 1], [1, 0], [1, 1]]
ys = [0, 0, 0, 1]
print(perceptron_accuracy(xs, ys, [1.0, 1.0], -1.5))  # 1.0
```

<!-- page -->

## Why the Step Function Blocks Deep Learning

**Watch out:**
- **Zero slope everywhere:** If you nudge `z = -0.5` to `z = -0.49`, the step output stays `0` — its derivative is `0` everywhere except at `z = 0`, where it jumps vertically and is undefined. Gradient-based training needs a smooth derivative that tells weights *which way* and *how far* to move.
- **Length mismatch:** `zip(weights, x)` silently stops at the shorter list if `len(weights) != len(x)`. Always verify your input dimension matches your weight vector length `(1×d)·(d×1)`.

## Key Points
- A perceptron computes `z = w · x + b` (shape `(1×d)·(d×1) → (1×1)`) and outputs `1` if `z >= 0.0` else `0`.
- Its hard step function has zero slope almost everywhere, making it unsuitable for gradient-based multi-layer training.
- Replacing the step with a smooth activation function (next lesson) turns a perceptron into a trainable neuron.
