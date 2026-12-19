# Prepare the Data

In this 3-part capstone, you build a complete pure-Python **`2 → 4 (sigmoid) → 3 (softmax)`** neural pipeline: **prepare → train → evaluate**.

Part 1 splits `(xs, ys)` with `random.Random(seed).shuffle(idx)` (putting the last `val_count` indices into validation and the rest into train) and standardises every feature using **population mean and std computed on `X_train` ONLY**:

```text
mean_j = sum(col_train) / n_train
std_j  = sqrt( sum((v - mean_j)^2) / n_train )
x_s    = (x - mean_j) / std_j   (or 0.0 if std_j == 0)
```

<!-- page -->

## Worked Hand-Trace: Train-Only Standardisation (Wrong Way vs Right Way)

Suppose 5 rows have feature 0 values `[10.0, 12.0, 14.0, 16.0, 100.0]`, and after splitting, `X_train` gets `[10.0, 12.0, 14.0, 16.0]` while `X_val` gets `[100.0]`:

- **Wrong way (standardise BEFORE splitting):**
  - Combined mean `= (10 + 12 + 14 + 16 + 100) / 5 = 30.4`, combined std `= 34.86`.
  - Training value `16.0` becomes `(16.0 - 30.4) / 34.86 = -0.413` — the unseen validation outlier `100.0` leaked into training and shifted every training row negative!
- **Right way (split FIRST, fit mean & std on `X_train` ONLY):**
  - `X_train` mean `= 13.0`, population std `= sqrt((9+1+1+9)/4) = sqrt(5.0) = 2.2361`.
  - `X_train_s = [-1.3416, -0.4472, +0.4472, +1.3416]` (exact mean `0.0`, std `1.0` → `is_standardised(X_train_s) == True`!).
  - `X_val_s` uses the **same** `(13.0, 2.2361)` → `(100.0 - 13.0) / 2.2361 = +38.9076`.

```python
import math
import random

def split_and_standardise(xs, ys, val_count, seed=42):
    idx = list(range(len(xs)))
    random.Random(seed).shuffle(idx)
    tr_idx, va_idx = idx[:-val_count], idx[-val_count:]
    X_tr = [xs[i] for i in tr_idx]; y_tr = [ys[i] for i in tr_idx]
    X_va = [xs[i] for i in va_idx]; y_va = [ys[i] for i in va_idx]
    d = len(xs[0])
    stats = []
    for j in range(d):
        col = [r[j] for r in X_tr]
        mu = sum(col) / len(col)
        std = math.sqrt(sum((v - mu) ** 2 for v in col) / len(col))
        stats.append((mu, std))
    scale = lambda M: [[0.0 if s == 0 else (v - m) / s for v, (m, s) in zip(r, stats)] for r in M]
    return scale(X_tr), y_tr, scale(X_va), y_va

def is_standardised(X, tol=1e-6):
    n, d = len(X), len(X[0])
    for j in range(d):
        col = [r[j] for r in X]
        mu = sum(col) / n
        std = math.sqrt(sum((v - mu) ** 2 for v in col) / n)
        if abs(mu) > tol or abs(std - 1.0) > tol:
            return False
    return True

X_tr_s, y_tr, X_va_s, y_va = split_and_standardise([[10.0], [12.0], [14.0], [16.0], [100.0]], [0, 0, 1, 1, 2], 1, seed=42)
print(is_standardised(X_tr_s))  # True
```

<!-- page -->

## Data Hygiene Traps

**Watch out:**
- **Checking `is_standardised(X_val_s)` instead of `X_train_s`:** Only `X_train_s` is guaranteed to have exact mean `0.0` and std `1.0`. `X_val_s` is transformed using training stats, so its mean and std will naturally differ slightly from `0.0` and `1.0` — that is proof you did NOT leak validation stats!

## Key Points
- Split first with `random.Random(seed)`, then fit `(mean, population_std)` on `X_train` only.
- Transform both `X_train` and `X_val` with the training stats; guard `std == 0` with `0.0`.
- `is_standardised(X_train_s)` verifies your training columns sit cleanly at mean `0.0`, std `1.0`.
