# Full k-Means Loop, Inertia & the Elbow Idea

Repeat **assign → update** until assignments stop changing (or up to `max_iters`).

To measure how tight the clusters are, compute **inertia** — the sum of squared distances from every point to its assigned centroid:

$$\text{Inertia} = \sum_{i=1}^{n} \| x_i - \mu_{c_i} \|^2$$

## Choosing $k$: The Elbow Idea

As $k$ increases, inertia always decreases (hitting `0` when $k = n$). Plotting inertia vs $k$ often shows a sharp bend (the **"elbow"**) where adding more clusters yields diminishing returns.
