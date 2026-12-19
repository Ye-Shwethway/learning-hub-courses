# One k-Means Iteration: Assign & Recompute

**k-Means** is an **unsupervised** clustering algorithm — there is no target vector `y`, only feature points `X`. You pick the number of clusters `k` and represent each cluster by its mean point, called a **centroid**.

Every k-Means iteration repeats two simple steps:
1. **Assign:** send each point to the index of its nearest centroid (by squared Euclidean distance; break ties by smallest centroid index).
2. **Recompute:** move each centroid to the coordinate-wise mean of all points assigned to it.

<!-- page -->

## Worked Hand-Trace: One Full k-Means Iteration

Take 4 points `points = [[0, 0], [2, 0], [8, 0], [10, 0]]` and initial centroids `centroids = [[0, 0], [6, 0]]`:

1. **Step 1 — Assign each point to its nearest centroid:**

| Point | Dist² to `c0 = [0, 0]` | Dist² to `c1 = [6, 0]` | Nearest cluster |
| --- | --- | --- | --- |
| `[0, 0]` | `(0-0)^2 = 0` | `(0-6)^2 = 36` | **`0`** |
| `[2, 0]` | `(2-0)^2 = 4` | `(2-6)^2 = 16` | **`0`** |
| `[8, 0]` | `(8-0)^2 = 64` | `(8-6)^2 = 4` | **`1`** |
| `[10, 0]` | `(10-0)^2 = 100` | `(10-6)^2 = 16` | **`1`** |

Assignments: `[0, 0, 1, 1]`.

2. **Step 2 — Recompute centroids:**
   - Cluster `0` members: `[0, 0]` and `[2, 0]` -> new `c0 = [(0 + 2)/2, (0 + 0)/2] = [1.0, 0.0]`.
   - Cluster `1` members: `[8, 0]` and `[10, 0]` -> new `c1 = [(8 + 10)/2, (0 + 0)/2] = [9.0, 0.0]`.

```python
def assign_clusters(points, centroids):
    assignments = []
    for p in points:
        best_i = min(
            range(len(centroids)),
            key=lambda i: (sum((a - b) ** 2 for a, b in zip(p, centroids[i])), i),
        )
        assignments.append(best_i)
    return assignments

def recompute_centroids(points, assignments, centroids):
    d = len(centroids[0])
    new_centroids = []
    for i, old_c in enumerate(centroids):
        members = [p for p, a in zip(points, assignments) if a == i]
        if not members:
            new_centroids.append(list(old_c))
        else:
            new_centroids.append([sum(p[j] for p in members) / len(members) for j in range(d)])
    return new_centroids

pts = [[0, 0], [2, 0], [8, 0], [10, 0]]
init_c = [[0, 0], [6, 0]]
asgn = assign_clusters(pts, init_c)
print(asgn)                                  # [0, 0, 1, 1]
print(recompute_centroids(pts, asgn, init_c))  # [[1.0, 0.0], [9.0, 0.0]]
```

<!-- page -->

## Handling Empty Clusters

**Watch out:**
- **Empty cluster division by zero:** If one initial centroid sits far from every data point, `members` for that cluster is empty (`len(members) == 0`). Dividing by `len(members)` crashes with `ZeroDivisionError`! Keep `list(old_c)` unchanged whenever a cluster has no assigned points.
- **No labels needed:** Unlike k-NN or logistic regression, k-Means never uses `y`.

## Key Points
- k-Means is unsupervised: it groups unlabeled points `X` around `k` centroids.
- Each iteration alternates **assign** (nearest centroid) and **recompute** (mean of assigned points).
- Guard empty clusters by keeping the previous centroid coordinates.
