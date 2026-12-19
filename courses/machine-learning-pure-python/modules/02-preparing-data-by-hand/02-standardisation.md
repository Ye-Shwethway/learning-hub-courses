# Standardisation (z-Scores) by Hand

Min-max scaling compresses normal data whenever a single outlier stretches the range. **Standardisation** (z-score scaling) centers each feature around mean `0.0` with population standard deviation `1.0`:

```text
mean = (1 / n) * sum(x_i)
var  = (1 / n) * sum((x_i - mean)^2)
std  = sqrt(var)
z_i  = (x_i - mean) / std
```

Because z-scores are not hard-bounded to `[0, 1]`, an outlier keeps a large z-score without squashing normal observations together.

<!-- page -->

## Worked Hand-Trace: Computing Mean, Std Dev & z-Scores

Let's trace `values = [10, 14, 18, 22]` by hand (`n = 4`):

1. **Mean:**
   ```text
   mean = (10 + 14 + 18 + 22) / 4 = 64 / 4 = 16.0
   ```
2. **Deviations & squared deviations:**

| `x_i` | `x_i - 16.0` | `(x_i - 16.0)^2` | `z_i = (x_i - 16.0) / 4.4721` |
| --- | --- | --- | --- |
| 10 | `-6.0` | `36.0` | `-1.3416` |
| 14 | `-2.0` | `4.0` | `-0.4472` |
| 18 | `+2.0` | `4.0` | `+0.4472` |
| 22 | `+6.0` | `36.0` | `+1.3416` |

3. **Population variance & standard deviation:**
   ```text
   var = (36 + 4 + 4 + 36) / 4 = 80 / 4 = 20.0
   std = sqrt(20.0) = 4.4721
   ```
4. **Verify:** The resulting z-scores have mean `0.0` and population std `1.0`.

```python
import math

def standardise(values):
    if not values:
        return []
    mean = sum(values) / len(values)
    var = sum((x - mean) ** 2 for x in values) / len(values)
    std = math.sqrt(var)
    if std == 0:
        return [0.0 for _ in values]
    return [(x - mean) / std for x in values]

def fit_standard_scaler(X_train):
    stats = []
    for j in range(len(X_train[0])):
        col = [row[j] for row in X_train]
        mean = sum(col) / len(col)
        var = sum((x - mean) ** 2 for x in col) / len(col)
        stats.append((mean, math.sqrt(var)))
    return stats

def transform_standard_scaler(X, stats):
    return [
        [0.0 if std == 0 else (v - mean) / std for v, (mean, std) in zip(row, stats)]
        for row in X
    ]

print([round(z, 4) for z in standardise([10, 14, 18, 22])])
# [-1.3416, -0.4472, 0.4472, 1.3416]
```

<!-- page -->

## Zero Standard Deviation & Outliers

**Watch out:**
- **Dividing by a zero standard deviation (`std == 0`):** If every training row in a column has the exact same value (for example `[5, 5, 5, 5]`), then `mean = 5.0`, `var = 0.0`, and `std = 0.0`. Dividing `(x - mean) / std` raises `ZeroDivisionError`. Always check `if std == 0:` and output `0.0`.
- **Population vs sample variance:** This course uses population variance (`/ len(values)`), matching `scikit-learn`'s `StandardScaler`. Using `len(values) - 1` produces slightly different numbers.

## Key Points
- Standardisation subtracts the column mean and divides by the population standard deviation (`math.sqrt(var)`).
- Always fit `(mean, std)` on `X_train` only, then pass `stats` to `transform_standard_scaler` for both train and test sets.
- Guard `std == 0` explicitly so constant features return `0.0` instead of crashing.
