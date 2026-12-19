# The Sigmoid Function & Probabilities

Linear regression outputs any real number from `-inf` to `+inf`. For binary classification (`0` or `1`), we want a **probability** between `0.0` and `1.0`. **Logistic regression** takes the same linear score `z = w · x + b` and squashes it through the **sigmoid** function:

```text
sigmoid(z) = 1.0 / (1.0 + exp(-z))
```

Key landmarks of sigmoid:
- At `z = 0`, `sigmoid(0) = 1 / (1 + 1) = 0.5` (the decision boundary).
- As `z -> +inf`, `sigmoid(z) -> 1.0`.
- As `z -> -inf`, `sigmoid(z) -> 0.0`.

To turn a probability into a hard class label (`0` or `1`), compare against a **threshold** (default `0.5`): predict `1` if `p >= threshold`, else `0`.

<!-- page -->

## Worked Hand-Trace: Scores -> Probabilities -> Classes

Take 4 examples `X = [[1], [2], [3], [4]]` with `weights = [1.5]`, `bias = -3.0`, and `threshold = 0.5`:

| `x` | `z = 1.5*x - 3.0` | `exp(-z)` | `p = 1 / (1 + exp(-z))` | Class (`p >= 0.5`) |
| --- | --- | --- | --- | --- |
| 1 | `-1.5` | `4.4817` | `0.1824` | `0` |
| 2 | `0.0` | `1.0000` | `0.5000` | `1` |
| 3 | `+1.5` | `0.2231` | `0.8176` | `1` |
| 4 | `+3.0` | `0.0498` | `0.9526` | `1` |

```python
import math

def sigmoid(z):
    if z >= 0:
        return 1.0 / (1.0 + math.exp(-z))
    ez = math.exp(z)
    return ez / (1.0 + ez)

def predict_proba(x, weights, bias):
    z = sum(xi * wi for xi, wi in zip(x, weights)) + bias
    return sigmoid(z)

def predict_classes(X, weights, bias, threshold=0.5):
    return [1 if predict_proba(x, weights, bias) >= threshold else 0 for x in X]

X = [[1], [2], [3], [4]]
probs = [round(predict_proba(x, [1.5], -3.0), 4) for x in X]
print(probs)                                      # [0.1824, 0.5, 0.8176, 0.9526]
print(predict_classes(X, [1.5], -3.0, 0.5))       # [0, 1, 1, 1]
```

<!-- page -->

## Numerical Stability in `sigmoid`

**Watch out:**
- **`math.exp(-z)` overflow:** When `z` is a large negative number like `-1000`, `-z` is `+1000` and `math.exp(1000)` raises `OverflowError: math range error`. Splitting into `if z >= 0: 1 / (1 + exp(-z))` and `else: ez = exp(z); ez / (1 + ez)` prevents overflow for any float `z`.
- **Confusing `z` with `p`:** Thresholding at `0.5` applies to the **probability** `p = sigmoid(z)`, which corresponds to `z >= 0.0`.

## Key Points
- Logistic regression computes `z = w · x + b` and maps `z` to a probability with `sigmoid(z)`.
- `sigmoid(0) == 0.5` is the natural boundary between class `0` and class `1`.
- Write a numerically stable `sigmoid(z)` so large negative `z` values never trigger `OverflowError`.
