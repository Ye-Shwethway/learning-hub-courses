# Building a Recursive Decision Tree

To grow a complete tree in pure Python, we combine two functions:

1. **`best_split(X, y)`:** loops over every feature `j` and every sorted unique value `t` in column `j`, partitions rows into `left` (`row[j] <= t`) and `right` (`row[j] > t`), skips any split where either side is empty, and returns `(best_feature, best_threshold, best_gini)`.
2. **`build_tree(X, y, max_depth=2, depth=0)`:** recursively builds a dictionary node:
   - Stop and return a **leaf** `{'leaf': True, 'label': majority_label}` if all labels are identical (pure), `depth >= max_depth`, or `best_split(X, y)` returns `None`.
   - Otherwise, split `(X, y)` on `(f, t)` and return `{'leaf': False, 'feature': f, 'threshold': t, 'left': build_tree(...), 'right': build_tree(...)}`.

<!-- page -->

## Worked Hand-Trace: Growing a Tree on 4 Points

Take `X = [[1, 0], [2, 1], [4, 0], [5, 1]]` and `y = [0, 0, 1, 1]` with `max_depth = 2`:

1. **Depth 0 (root):** `y` is mixed (`{0: 2, 1: 2}`). `best_split` tests feature 0 thresholds `1, 2, 4` (`5` gives empty right -> skipped) and feature 1 threshold `0`.
   - Best split: `(feature=0, threshold=2, gini=0.0)`.
   - Left subset: `X_l = [[1, 0], [2, 1]]`, `y_l = [0, 0]`
   - Right subset: `X_r = [[4, 0], [5, 1]]`, `y_r = [1, 1]`
2. **Depth 1 (left child):** `y_l = [0, 0]` is pure -> leaf `{'leaf': True, 'label': 0}`.
3. **Depth 1 (right child):** `y_r = [1, 1]` is pure -> leaf `{'leaf': True, 'label': 1}`.

```python
from collections import Counter

def _gini(labels):
    n = len(labels)
    return 0.0 if n == 0 else 1.0 - sum((c / n) ** 2 for c in Counter(labels).values())

def best_split(X, y):
    best = None
    n, d = len(X), len(X[0])
    for j in range(d):
        for t in sorted(set(row[j] for row in X)):
            yl = [yi for row, yi in zip(X, y) if row[j] <= t]
            yr = [yi for row, yi in zip(X, y) if row[j] > t]
            if not yl or not yr:
                continue
            score = (len(yl) / n) * _gini(yl) + (len(yr) / n) * _gini(yr)
            if best is None or score < best[2]:
                best = (j, t, score)
    return best

def build_tree(X, y, max_depth=2, depth=0):
    counts = Counter(y)
    majority = min(counts.items(), key=lambda kv: (-kv[1], kv[0]))[0]
    if len(counts) == 1 or depth >= max_depth:
        return {"leaf": True, "label": majority}
    split = best_split(X, y)
    if split is None:
        return {"leaf": True, "label": majority}
    f, t, _ = split
    Xl, yl, Xr, yr = [], [], [], []
    for row, yi in zip(X, y):
        if row[f] <= t:
            Xl.append(row); yl.append(yi)
        else:
            Xr.append(row); yr.append(yi)
    return {
        "leaf": False, "feature": f, "threshold": t,
        "left": build_tree(Xl, yl, max_depth, depth + 1),
        "right": build_tree(Xr, yr, max_depth, depth + 1),
    }

X = [[1, 0], [2, 1], [4, 0], [5, 1]]
y = [0, 0, 1, 1]
print(best_split(X, y))   # (0, 2, 0.0)
print(build_tree(X, y))   # {'leaf': False, 'feature': 0, 'threshold': 2, 'left': {'leaf': True, 'label': 0}, 'right': {'leaf': True, 'label': 1}}
```

<!-- page -->

## Preventing Runaway Trees

**Watch out:**
- **Unbounded depth (`max_depth` omitted):** On noisy datasets, an unconstrained tree keeps splitting until every leaf holds 1 training example — 100% training accuracy and terrible test generalization (overfitting).
- **Empty split infinite recursion:** Always skip thresholds where `not yl or not yr`, otherwise a recursive call receives the exact same `(X, y)` forever.

## Key Points
- `best_split` scans every feature and sorted unique threshold, skipping empty splits and keeping the first split on ties.
- `build_tree` stops at pure nodes, `depth >= max_depth`, or when no valid split exists.
- Representing nodes as plain Python dicts makes trees easy to inspect, test, and walk.
