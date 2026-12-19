# Gaussian Naive Bayes for Numeric Features

When features are continuous numbers (like height or latency) rather than discrete categories, we cannot count exact value matches. **Gaussian Naive Bayes (GNB)** models each feature `j` inside each class `c` as a bell curve (Gaussian) defined by its training `(mean, var + 1e-6)`:

```text
log P(x_j | c) = -0.5 * log(2 * pi * var) - ((x_j - mean)^2) / (2 * var)
```

Instead of multiplying tiny probabilities together, we **sum their logarithms** to get the class log-posterior:

```text
log_post(c | x) = log(prior_c) + sum_j log P(x_j | c)
```

<!-- page -->

## Worked Hand-Trace: Gaussian Log-Posterior on 4 Points

Take 4 1D points `X = [[1.0], [2.0], [8.0], [9.0]]` with `y = [0, 0, 1, 1]`, and classify `query = [2.5]`:

1. **Fit per-class statistics (population variance + `1e-6` floor):**
   - Class `0` (`[1.0, 2.0]`): `prior = 0.5`, `mean = 1.5`, `var = ((1-1.5)^2 + (2-1.5)^2)/2 + 1e-6 = 0.250001`.
   - Class `1` (`[8.0, 9.0]`): `prior = 0.5`, `mean = 8.5`, `var = 0.250001`.
2. **Score `x = [2.5]` (`log(0.5) = -0.6931`, `-0.5 * log(2*pi*0.25) = -0.2258`):**
   - Class `0`: `-0.6931 - 0.2258 - (2.5 - 1.5)^2 / 0.5 = -0.9189 - 2.0000 = -2.9189`
   - Class `1`: `-0.6931 - 0.2258 - (2.5 - 8.5)^2 / 0.5 = -0.9189 - 72.0000 = -72.9189`
3. **Decision:** `-2.9189 > -72.9189` -> predict class **`0`**!

```python
import math

def fit_gnb(X, y):
    n, d = len(X), len(X[0])
    by_cls = {}
    for row, cls in zip(X, y):
        by_cls.setdefault(cls, []).append(row)
    model = {}
    for cls, rows in by_cls.items():
        m = len(rows)
        stats = []
        for j in range(d):
            col = [r[j] for r in rows]
            mean = sum(col) / m
            var = sum((v - mean) ** 2 for v in col) / m + 1e-6
            stats.append((mean, var))
        model[cls] = {"prior": m / n, "stats": stats}
    return model

def predict_gnb(model, x):
    best_cls, best_score = None, None
    for cls in sorted(model):
        info = model[cls]
        score = math.log(info["prior"])
        for val, (mean, var) in zip(x, info["stats"]):
            score += -0.5 * math.log(2 * math.pi * var) - ((val - mean) ** 2) / (2 * var)
        if best_score is None or score > best_score:
            best_cls, best_score = cls, score
    return best_cls

m = fit_gnb([[1.0], [2.0], [8.0], [9.0]], [0, 0, 1, 1])
print(predict_gnb(m, [2.5]))  # 0
print(predict_gnb(m, [7.5]))  # 1
```

<!-- page -->

## Underflow & Zero-Variance Guards

**Watch out:**
- **Floating-point underflow:** Multiplying 50 small probabilities like `0.001^50 = 1e-150` quickly underflows to `0.0`, making every class tie at `0.0`. Adding log-probabilities keeps numbers well-behaved and numerically stable.
- **Zero variance in a class:** If all training rows in class `c` have the exact same value for feature `j`, `var == 0.0` causes `ZeroDivisionError` and `math.log(0)`. Adding the `+ 1e-6` variance floor prevents both crashes.

## Key Points
- Gaussian Naive Bayes fits a per-class prior and per-feature `(mean, var + 1e-6)`.
- Summing log-probabilities avoids floating-point underflow when multiplying across many features.
- Naive Bayes assumes features are conditionally **independent** given the class label.
