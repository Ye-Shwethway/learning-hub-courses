# k-NN Classification & Regression

Once you have the `k` nearest training indices for a `query`, making a prediction takes one line:

- **k-NN Classification (`knn_classify`):** take the `k` nearest labels and return the **majority vote** (most frequent class). Break vote ties deterministically by choosing the **smallest** label.
- **k-NN Regression (`knn_regress`):** take the `k` nearest numeric targets and return their **mean**.

<!-- page -->

## Worked Hand-Trace: `k = 3` Classification & Regression

Using the same 4 points `X_train = [[1, 2], [2, 3], [6, 5], [7, 7]]` and `query = [3, 3]`, we already found the `k = 3` nearest indices: **`[1, 0, 2]`** (distances `1.0`, `2.2361`, `3.6056`).

1. **Classification** with `y_cls = [1, 1, 0, 0]`:
   - Neighbour labels for `[1, 0, 2]`: `[y[1], y[0], y[2]] = [1, 1, 0]`
   - Vote counts: `{1: 2, 0: 1}` -> majority winner is **`1`**.
   - If instead `k = 2` gave labels `[1, 0]` (a 1–1 tie), sorting by `(-count, label)` picks the smallest tied label **`0`**.
2. **Regression** with `y_reg = [14.0, 10.0, 22.0, 30.0]`:
   - Neighbour targets for `[1, 0, 2]`: `[10.0, 14.0, 22.0]`
   - Mean: `(10.0 + 14.0 + 22.0) / 3 = 46.0 / 3 = 15.3333`.

```python
import math
from collections import Counter

def knn_classify(X_train, y_train, query, k=3):
    scored = sorted(
        (math.sqrt(sum((a - b) ** 2 for a, b in zip(row, query))), idx)
        for idx, row in enumerate(X_train)
    )
    labels = [y_train[idx] for _, idx in scored[:k]]
    counts = Counter(labels)
    return min(counts.items(), key=lambda kv: (-kv[1], kv[0]))[0]

def knn_regress(X_train, y_train, query, k=3):
    scored = sorted(
        (math.sqrt(sum((a - b) ** 2 for a, b in zip(row, query))), idx)
        for idx, row in enumerate(X_train)
    )
    return sum(y_train[idx] for _, idx in scored[:k]) / k

X_train = [[1, 2], [2, 3], [6, 5], [7, 7]]
print(knn_classify(X_train, [1, 1, 0, 0], [3, 3], k=3))          # 1
print(round(knn_regress(X_train, [14.0, 10.0, 22.0, 30.0], [3, 3], k=3), 4))  # 15.3333
```

<!-- page -->

## Choosing `k`: Overfitting vs Underfitting

**Watch out:**
- **`k = 1` overfits:** A single noisy outlier in `X_train` creates an island of wrong predictions around itself, yielding jagged decision boundaries that memorize training noise.
- **`k` too large underfits:** As `k` approaches `len(X_train)`, every query pulls in almost the entire dataset and predicts the same global majority class (or global mean).
- **Prediction cost:** k-NN does zero work at "fit" time, yet scans every training row at prediction time (`O(n * d)` per query).

## Key Points
- `knn_classify` predicts the majority label among the `k` nearest training rows (breaking vote ties by smallest label).
- `knn_regress` predicts the mean of the `k` nearest training targets.
- Small `k` (especially `k = 1`) risks overfitting noise; tune `k` on a validation split.
