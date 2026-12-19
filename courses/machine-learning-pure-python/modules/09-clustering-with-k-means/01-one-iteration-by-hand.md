# One k-Means Iteration: Assign & Recompute

**k-Means** groups unlabeled points into $k$ clusters by repeating two simple steps:

1. **Assign:** each point joins the centroid with the smallest squared Euclidean distance (breaking ties by smaller centroid index).
2. **Update:** each centroid moves to the mean of all points assigned to it (if a cluster receives zero points, keep its old centroid).

Tracing one full step by hand makes the entire algorithm crystal clear.
