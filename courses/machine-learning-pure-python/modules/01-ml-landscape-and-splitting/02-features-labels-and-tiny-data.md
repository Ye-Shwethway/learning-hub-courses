# Features (X), Labels (y) & Tiny Plain-Python Tables

Before any ML algorithm can learn, we split a table of records into two clean structures:

- **`X` (the feature matrix):** a list of rows, where each row is a list of input numbers (one column per feature).
- **`y` (the target vector):** a flat list of labels, one per row, in the exact same row order as `X`.

Keeping `X` as a plain Python list-of-lists and `y` as a plain list means every algorithm in this course works with zero external libraries.

<!-- page -->

## Worked Trace: Table Dicts to `(X, y)` and Columns

Suppose you start with 4 tiny housing records as a list of dictionaries:

```python
rows = [
    {"sqft": 600,  "rooms": 2, "price": 120},
    {"sqft": 900,  "rooms": 3, "price": 180},
    {"sqft": 1200, "rooms": 3, "price": 230},
    {"sqft": 1500, "rooms": 4, "price": 300},
]
```

With `feature_keys = ["sqft", "rooms"]` and `target_key = "price"`:

1. Extract each row's features in `feature_keys` order:
   - Row 0 -> `[600, 2]`, target `120`
   - Row 1 -> `[900, 3]`, target `180`
   - Row 2 -> `[1200, 3]`, target `230`
   - Row 3 -> `[1500, 4]`, target `300`
2. Pull column `0` (`sqft`) from `X` using `get_column(X, 0)`: `[600, 900, 1200, 1500]`.
3. Pull column `1` (`rooms`) from `X` using `get_column(X, 1)`: `[2, 3, 3, 4]`.

```python
def split_xy(rows, feature_keys, target_key):
    X = [[row[k] for k in feature_keys] for row in rows]
    y = [row[target_key] for row in rows]
    return (X, y)

def get_column(X, col_index):
    return [row[col_index] for row in X]

X, y = split_xy(rows, ["sqft", "rooms"], "price")
print(X)                  # [[600, 2], [900, 3], [1200, 3], [1500, 4]]
print(y)                  # [120, 180, 230, 300]
print(get_column(X, 1))   # [2, 3, 3, 4]
```

<!-- page -->

## Checking Alignment & Data Safety

**Watch out:**
- **Leaving the target inside `feature_keys`:** If `"price"` accidentally appears in `feature_keys`, your model will see the answer inside `X` during training and report near-perfect scores that completely collapse in production.
- **Row order mismatch:** `X[i]` and `y[i]` must always refer to the same original record. Never sort or filter `X` without applying the exact same operation to `y`.

## Key Points
- Every supervised dataset is represented as feature matrix `X` (list of rows) and target vector `y` (list of labels).
- `split_xy` converts raw dictionaries into aligned `(X, y)` lists in a single pass.
- `get_column(X, j)` extracts feature `j` across all rows — a helper you will reuse for scaling, encoding, and tree splitting.
