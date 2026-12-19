# Full k-Means Loop, Inertia & the Elbow Idea

Running the full k-Means algorithm simply repeats `assign_clusters` and `recompute_centroids` until assignments stop changing (convergence) or `max_iters` is reached.

To score how tight the resulting clusters are, we compute **inertia** — the sum of squared Euclidean distances from every point to its assigned centroid:

```text
inertia = sum( sum((p_j - centroid[a_i][j])^2) for i, p in enumerate(points) )
```

To choose `k` in practice, the **elbow method** plots `inertia` against `k = 1, 2, 3, ...` and looks for the "bend" where adding another cluster stops giving a large drop in inertia.

<!-- page -->

## Worked Hand-Trace: Convergence & Inertia on 4 Points

Continue our 4-point example `points = [[0, 0], [2, 0], [8, 0], [10, 0]]` with `init_centroids = [[0, 0], [6, 0]]`:

- **Iteration 1:**
  - `assignments = [0, 0, 1, 1]`
  - `centroids` move from `[[0, 0], [6, 0]]` to `[[1.0, 0.0], [9.0, 0.0]]`
- **Iteration 2:**
  - `assignments = [0, 0, 1, 1]` — identical to Iteration 1 -> **converged! Stop early.**
- **Final inertia:**
  - `[0, 0]` to `[1, 0]`: `(0 - 1)^2 = 1.0`
  - `[2, 0]` to `[1, 0]`: `(2 - 1)^2 = 1.0`
  - `[8, 0]` to `[9, 0]`: `(8 - 9)^2 = 1.0`
  - `[10, 0]` to `[9, 0]`: `(10 - 9)^2 = 1.0`
  - Total **`inertia = 4.0`**.

```python
def fit_kmeans(points, init_centroids, max_iters=20):
    centroids = [list(c) for c in init_centroids]
    d = len(centroids[0])
    assignments = None
    for _ in range(max_iters):
        new_asgn = [
            min(range(len(centroids)), key=lambda i: (sum((a - b) ** 2 for a, b in zip(p, centroids[i])), i))
            for p in points
        ]
        if new_asgn == assignments:
            break
        assignments = new_asgn
        new_c = []
        for i, old_c in enumerate(centroids):
            members = [p for p, a in zip(points, assignments) if a == i]
            new_c.append(list(old_c) if not members else [sum(p[j] for p in members) / len(members) for j in range(d)])
        centroids = new_c
    inertia = sum(
        sum((a - b) ** 2 for a, b in zip(p, centroids[a_idx]))
        for p, a_idx in zip(points, assignments)
    )
    return (centroids, assignments, inertia)

c, asgn, inertia = fit_kmeans([[0, 0], [2, 0], [8, 0], [10, 0]], [[0, 0], [6, 0]])
print(c, asgn, inertia)  # [[1.0, 0.0], [9.0, 0.0]] [0, 0, 1, 1] 4.0
```

<!-- page -->

## Initialisation & Choosing `k`

**Watch out:**
- **Bad initialisation:** k-Means only guarantees convergence to a *local* minimum. If two starting centroids begin right next to each other inside one cloud, they can split one real cluster in half while merging two separate clusters. In practice, run k-Means several times with different seeds and keep the lowest inertia.
- **Blindly minimizing inertia picks `k = n`:** Inertia always shrinks as `k` grows; at `k = n` (one cluster per point), inertia hits `0.0` with zero useful grouping! Always look for the elbow bend rather than the minimum inertia.

## Key Points
- `fit_kmeans` repeats assign -> recompute until assignments stabilize or `max_iters` is reached.
- Inertia measures total within-cluster squared distance; lower means tighter clusters for a fixed `k`.
- Use the elbow plot (inertia vs `k`) to balance tightness against cluster count.
