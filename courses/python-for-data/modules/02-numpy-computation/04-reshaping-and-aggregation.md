# Reshaping, Stacking & Axis Aggregations

- `arr.reshape(rows, cols)` changes dimensions (use `-1` for one inferred dimension).
- `arr.ravel()` flattens to 1D; `arr.T` transposes rows and columns.
- `np.vstack([a, b])` stacks vertically (more rows); `np.hstack([a, b])` stacks horizontally (more columns).

## Understanding `axis`

- `axis=0` collapses **down each column** (one result per column).
- `axis=1` collapses **across each row** (one result per row).
- Omitting `axis` aggregates across the entire array (`sum`, `mean`, `min`, `max`, `std`).
