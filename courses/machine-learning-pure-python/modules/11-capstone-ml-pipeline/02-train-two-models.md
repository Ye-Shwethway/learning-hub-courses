# Capstone Part 2: Train Logistic Regression & k-NN

Never trust a single model in isolation. In Part 2, we take the exact same scaled split `(X_train, y_train, X_test)` produced in Part 1 and run two completely different model families side by side:

- **Logistic Regression:** a parametric linear classifier that learns weights `(w, b)` via log-loss gradient descent.
- **k-NN (`k = 3`):** a non-parametric distance-based classifier that stores `X_train` and predicts by majority vote of the `k` nearest scaled neighbours.

Comparing both on the **exact same test split** ensures any score difference comes from the models themselves, not luck of the draw.

<!-- page -->

## Worked End-to-End Mini-Pipeline (Part 2 of 3)

Continuing our scaled ticket dataset from Part 1, train both models and collect their predictions on `X_test`:

```python
import math
from collections import Counter

def train_and_predict_both(X_train, y_train, X_test, lr=0.2, epochs=300, k=3):
    n, d = len(X_train), len(X_train[0])
    w = [0.0] * d
    b = 0.0
    for _ in range(epochs):
        gw = [0.0] * d
        gb = 0.0
        for x, yi in zip(X_train, y_train):
            z = sum(xi * wi for xi, wi in zip(x, w)) + b
            p = 1.0 / (1.0 + math.exp(-z)) if z >= 0 else math.exp(z) / (1.0 + math.exp(z))
            err = p - yi
            for j in range(d):
                gw[j] += err * x[j]
            gb += err
        for j in range(d):
            w[j] -= lr * (gw[j] / n)
        b -= lr * (gb / n)
    logreg_preds = []
    for x in X_test:
        z = sum(xi * wi for xi, wi in zip(x, w)) + b
        p = 1.0 / (1.0 + math.exp(-z)) if z >= 0 else math.exp(z) / (1.0 + math.exp(z))
        logreg_preds.append(1 if p >= 0.5 else 0)
    knn_preds = []
    for q in X_test:
        scored = sorted(
            (math.sqrt(sum((a - c) ** 2 for a, c in zip(row, q))), idx)
            for idx, row in enumerate(X_train)
        )
        counts = Counter(y_train[idx] for _, idx in scored[:k])
        knn_preds.append(min(counts.items(), key=lambda kv: (-kv[1], kv[0]))[0])
    return (logreg_preds, knn_preds)

X_tr = [[-1.22, -1.07, -0.71], [0.0, -0.27, -0.71], [1.22, 1.34, 1.41]]
y_tr = [0, 0, 1]
X_te = [[0.73, 0.78, 1.41]]
print(train_and_predict_both(X_tr, y_tr, X_te, k=1))  # ([1], [1])
```

Both models agree on predicting `1` (escalated) for the high-wait, high-complexity phone ticket!

<!-- page -->

## Fair Model Comparison Rules

**Watch out:**
- **Different splits for different models:** Never re-run `train_test_split` with a different seed per model — one model could simply get easier test rows.
- **Forgetting deterministic tie-breaks in k-NN:** Sort distances by `(distance, row_index)` and vote counts by `(-count, label)` so results are 100% reproducible.

## Key Points
- Training two distinct model families (linear vs distance-based) on the same split gives a grounded baseline comparison.
- Logistic regression learns compact weights `(w, b)` at training time; k-NN stores `X_train` and computes distances at prediction time.
- Shared preprocessing from Part 1 ensures both models see identically scaled inputs.
