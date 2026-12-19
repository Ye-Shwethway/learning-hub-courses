# MAE, MSE, RMSE & R² by Hand

Once a regression model outputs predictions `y_pred`, we compare them against true targets `y_true` using four standard metrics:

- **MAE (Mean Absolute Error):** `(1/n) * sum(|y_pred - y_true|)` — average mistake in original units.
- **MSE (Mean Squared Error):** `(1/n) * sum((y_pred - y_true)^2)` — penalizes large mistakes heavily.
- **RMSE (Root Mean Squared Error):** `sqrt(MSE)` — brings MSE back into original target units.
- **R² (Coefficient of Determination):** `1 - SS_res / SS_tot`, comparing your model's squared error (`SS_res`) against a baseline that always predicts `mean(y_true)` (`SS_tot`).

<!-- page -->

## Worked Hand-Trace: All Four Metrics on 4 Points

Take `y_true = [10, 20, 30, 40]` (`mean_y = 25.0`) and `y_pred = [12, 18, 33, 37]`:

| `y_true` | `y_pred` | `|err|` | `err^2` | `(y_true - 25)^2` |
| --- | --- | --- | --- | --- |
| 10 | 12 | `2` | `4` | `225` |
| 20 | 18 | `2` | `4` | `25` |
| 30 | 33 | `3` | `9` | `25` |
| 40 | 37 | `3` | `9` | `225` |
| **Sum** | | **10** | **26** (`SS_res`) | **500** (`SS_tot`) |

Now compute each metric:
- `MAE  = 10 / 4 = 2.5`
- `MSE  = 26 / 4 = 6.5`
- `RMSE = sqrt(6.5) = 2.5495`
- `R²   = 1 - (26 / 500) = 1 - 0.052 = 0.948`

```python
import math

def regression_metrics(y_true, y_pred):
    n = len(y_true)
    mae = sum(abs(p - t) for t, p in zip(y_true, y_pred)) / n
    ss_res = sum((p - t) ** 2 for t, p in zip(y_true, y_pred))
    mse = ss_res / n
    rmse = math.sqrt(mse)
    mean_y = sum(y_true) / n
    ss_tot = sum((t - mean_y) ** 2 for t in y_true)
    r2 = 0.0 if ss_tot == 0 else 1.0 - (ss_res / ss_tot)
    return {"mae": mae, "mse": mse, "rmse": rmse, "r2": r2}

m = regression_metrics([10, 20, 30, 40], [12, 18, 33, 37])
print({k: round(v, 4) for k, v in m.items()})
# {'mae': 2.5, 'mse': 6.5, 'rmse': 2.5495, 'r2': 0.948}
```

<!-- page -->

## Interpreting R² Correctly

**Watch out:**
- **`R² = 0.0` does not mean "zero error":** It means your model is no better than ignoring `X` and predicting `mean(y_true)` for every row. Even worse, `R²` can be **negative** when predictions are worse than predicting the mean!
- **Constant `y_true` (`SS_tot == 0`):** Guard `if ss_tot == 0` so you never divide by zero.

## Key Points
- MAE treats all error sizes linearly; MSE and RMSE penalize large errors more strongly.
- `RMSE = math.sqrt(MSE)` restores the original units of `y`.
- `R² = 1.0` is a perfect fit; `R² = 0.0` matches the constant-mean baseline.
