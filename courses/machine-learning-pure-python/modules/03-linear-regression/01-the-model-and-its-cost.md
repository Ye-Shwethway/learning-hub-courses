# Linear Model Prediction & MSE Cost Function

In **linear regression**, we predict a continuous target `y_hat` by taking a weighted sum of the row's features plus a constant offset called the **bias** `b`:

```text
y_hat = w_0 * x_0 + w_1 * x_1 + ... + w_{d-1} * x_{d-1} + b
```

To measure how good a candidate `(weights, bias)` pair is across `n` training rows, we compute the **Mean Squared Error (MSE)** cost:

```text
MSE = (1 / n) * sum( (y_hat_i - y_i)^2 )
```

Squaring each error `(y_hat_i - y_i)` serves two purposes: positive and negative errors cannot cancel each other out, and large mistakes are penalized much more heavily than small ones.

<!-- page -->

## Worked Hand-Trace: Predictions & MSE on 4 Points

Take `X = [[1], [2], [3], [4]]`, `y = [3, 5, 7, 9]`, and candidate parameters `weights = [1.5]`, `bias = 1.0`:

| Row `i` | `x_i` | True `y_i` | `y_hat = 1.5*x + 1.0` | Error `y_hat - y` | Squared error |
| --- | --- | --- | --- | --- | --- |
| 0 | 1 | 3 | `2.5` | `-0.5` | `0.25` |
| 1 | 2 | 5 | `4.0` | `-1.0` | `1.00` |
| 2 | 3 | 7 | `5.5` | `-1.5` | `2.25` |
| 3 | 4 | 9 | `7.0` | `-2.0` | `4.00` |

Sum of squared errors: `0.25 + 1.00 + 2.25 + 4.00 = 7.50`.
Divide by `n = 4`: `MSE = 7.50 / 4 = 1.875`.

With the true parameters `weights = [2.0], bias = 1.0`, every error is `0.0` and `MSE = 0.0`.

```python
def predict_row(x, weights, bias):
    return sum(xi * wi for xi, wi in zip(x, weights)) + bias

def mse_cost(X, y, weights, bias):
    n = len(y)
    return sum((predict_row(x, weights, bias) - yi) ** 2 for x, yi in zip(X, y)) / n

X = [[1], [2], [3], [4]]
y = [3, 5, 7, 9]
print(mse_cost(X, y, [1.5], 1.0))  # 1.875
print(mse_cost(X, y, [2.0], 1.0))  # 0.0
```

<!-- page -->

## Common Mistakes in Cost Functions

**Watch out:**
- **Forgetting to square the errors:** Simply averaging `(y_hat - y)` lets a `+10` error and a `-10` error cancel out to `0.0`, falsely claiming a terrible line is perfect.
- **Dividing by `len(weights)` instead of `len(y)`:** MSE averages over the number of **examples** `n`, not the number of features `d`.

## Key Points
- A linear model computes `dot(x, weights) + bias` for each row.
- MSE squares each residual `(y_hat - y)` and averages across all `n` examples.
- Training linear regression means finding the `(weights, bias)` that minimize MSE.
