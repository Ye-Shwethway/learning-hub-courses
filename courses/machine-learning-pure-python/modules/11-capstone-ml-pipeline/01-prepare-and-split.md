# Capstone Part 1: Clean, Encode, Split & Scale

In this 3-part capstone, you assemble a complete, leak-free ML pipeline in pure Python for predicting whether a customer support ticket will be **escalated** (`1`) or resolved normally (`0`).

Each raw ticket dictionary has:
- `'wait_mins'`: float or `None` (missing)
- `'complexity'`: float
- `'channel'`: `'phone'` -> `1.0`, `'web'` -> `0.0`
- `'escalated'`: `0` or `1` (target `y`)

The pipeline order is non-negotiable:
1. Encode row-level values (`'phone' -> 1.0`, `'web' -> 0.0`) and extract `(X, y)`.
2. Split with `random.Random(seed).shuffle(indices)` (`n_test = int(len(rows) * test_ratio)`).
3. Fit the mean imputer for `'wait_mins'` on **`X_train` only**, then apply to both `X_train` and `X_test`.
4. Fit standardisation `(mean, population_std)` on **`X_train` only**, then transform both `X_train` and `X_test`.

<!-- page -->

## Worked End-to-End Mini-Pipeline (Part 1 of 3)

Trace 4 tiny tickets through `prepare_tickets(rows, test_ratio=0.25, seed=42)`:

```python
import math
import random

rows = [
    {"wait_mins": 5.0,  "complexity": 1.0, "channel": "web",   "escalated": 0},
    {"wait_mins": None, "complexity": 2.0, "channel": "web",   "escalated": 0},
    {"wait_mins": 25.0, "complexity": 4.0, "channel": "phone", "escalated": 1},
    {"wait_mins": 30.0, "complexity": 5.0, "channel": "phone", "escalated": 1},
]

def prepare_tickets(rows, test_ratio=0.25, seed=42):
    X = [
        [r["wait_mins"], float(r["complexity"]), 1.0 if r["channel"] == "phone" else 0.0]
        for r in rows
    ]
    y = [r["escalated"] for r in rows]
    indices = list(range(len(rows)))
    random.Random(seed).shuffle(indices)
    n_test = int(len(rows) * test_ratio)
    test_idx, train_idx = indices[:n_test], indices[n_test:]
    X_tr = [list(X[i]) for i in train_idx]
    X_te = [list(X[i]) for i in test_idx]
    y_tr = [y[i] for i in train_idx]
    y_te = [y[i] for i in test_idx]
    # Impute wait_mins (col 0) using train mean only
    valid_w = [r[0] for r in X_tr if r[0] is not None]
    w_mean = sum(valid_w) / len(valid_w) if valid_w else 0.0
    for r in X_tr:
        if r[0] is None: r[0] = w_mean
    for r in X_te:
        if r[0] is None: r[0] = w_mean
    # Standardise all 3 features using train mean & population std only
    stats = []
    for j in range(3):
        col = [r[j] for r in X_tr]
        mu = sum(col) / len(col)
        std = math.sqrt(sum((v - mu) ** 2 for v in col) / len(col))
        stats.append((mu, std))
    scale = lambda M: [[0.0 if s == 0 else (v - m) / s for v, (m, s) in zip(r, stats)] for r in M]
    return (scale(X_tr), scale(X_te), y_tr, y_te)

X_tr_s, X_te_s, y_tr, y_te = prepare_tickets(rows)
print(y_tr, y_te)                                  # [0, 1, 0] [1]
print([[round(v, 2) for v in r] for r in X_te_s])  # [[0.73, 0.78, 1.41]]
```

Notice how `seed=42` puts row 2 (`wait_mins=25.0, escalated=1`) in test, so `w_mean` is computed from train rows `(5.0 + 30.0) / 2 = 17.5` — never touching the test row's `25.0`!

<!-- page -->

## Train/Test Contamination Checklist

**Watch out:**
- **Imputing or scaling before splitting:** Averaging `'wait_mins'` across all rows before `shuffle` leaks test-set values into `X_train`.
- **Forgetting `if std == 0`:** On tiny splits, a binary column like `channel` can end up all `0.0` or all `1.0` in `X_train` — always guard `std == 0` by outputting `0.0`.

## Key Points
- Encode deterministic row-level mappings first, then split with a fixed seed (`random.Random(seed)`).
- Fit both the missing-value imputer and the standard scaler on `X_train` exclusively.
- Reuse the fitted training stats to transform `X_test` cleanly.
