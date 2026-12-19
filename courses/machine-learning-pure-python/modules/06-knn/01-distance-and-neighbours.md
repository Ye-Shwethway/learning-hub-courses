# Euclidean Distance & Finding k Nearest Rows

Unlike linear or logistic regression, **k-Nearest Neighbours (k-NN)** learns no weights at all. It simply stores `(X_train, y_train)` and, when asked to predict for a new `query` row, finds the `k` closest training rows using **Euclidean distance**:

```text
distance(a, b) = sqrt( sum( (a_j - b_j)^2 ) )
```

To make neighbour selection deterministic when two training rows are equally close, sort by the tuple `(distance, row_index)` and take the first `k` indices.

<!-- page -->

## Worked Hand-Trace: Distance Table for 4 Training Points

Suppose `X_train = [[1, 2], [2, 3], [6, 5], [7, 7]]` and `query = [3, 3]`:

| Row index | Point `a` | `dx = a_0 - 3` | `dy = a_1 - 3` | `dx^2 + dy^2` | Euclidean distance |
| --- | --- | --- | --- | --- | --- |
| 0 | `[1, 2]` | `-2` | `-1` | `4 + 1 = 5` | `sqrt(5) = 2.2361` |
| 1 | `[2, 3]` | `-1` | `0` | `1 + 0 = 1` | `sqrt(1) = 1.0000` |
| 2 | `[6, 5]` | `+3` | `+2` | `9 + 4 = 13` | `sqrt(13) = 3.6056` |
| 3 | `[7, 7]` | `+4` | `+4` | `16 + 16 = 32` | `sqrt(32) = 5.6569` |

Sorted by `(distance, index)`: `[(1.0, 1), (2.2361, 0), (3.6056, 2), (5.6569, 3)]`.
For `k = 2`, the nearest indices are **`[1, 0]`**; for `k = 3`, **`[1, 0, 2]`**.

```python
import math

def euclidean(a, b):
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b)))

def k_nearest_indices(X_train, query, k):
    scored = [(euclidean(row, query), idx) for idx, row in enumerate(X_train)]
    scored.sort()
    return [idx for _, idx in scored[:k]]

X_train = [[1, 2], [2, 3], [6, 5], [7, 7]]
print(round(euclidean([1, 2], [3, 3]), 4))        # 2.2361
print(k_nearest_indices(X_train, [3, 3], k=3))    # [1, 0, 2]
```

<!-- page -->

## Why Feature Scaling Is Mandatory for k-NN

**Watch out:**
- **Large-scale features dominate Euclidean distance:** Suppose feature 0 is `age` (20–60) and feature 1 is `income` (30,000–80,000). Comparing `[25, 50000]` to `[45, 55000]`:
  - `age` squared difference: `(45 - 25)^2 = 400`
  - `income` squared difference: `(55000 - 50000)^2 = 25,000,000`
  - `age` contributes less than **0.002%** of the distance — k-NN effectively ignores `age` unless you standardise or min-max scale both features first!

## Key Points
- Euclidean distance measures straight-line distance between two numeric feature vectors.
- Sorting `(distance, index)` breaks distance ties deterministically by earlier row index.
- Always scale features (fitted on `X_train` only) before running k-NN so no single large-range column drowns out the others.
