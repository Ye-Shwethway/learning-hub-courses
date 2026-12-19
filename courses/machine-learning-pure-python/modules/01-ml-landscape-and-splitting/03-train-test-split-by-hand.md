# Writing `train_test_split` by Hand

If you evaluate a model on the exact same rows it trained on, a model that simply memorizes every row will score 100% — and fail on new data. To measure how well a model **generalizes**, we split `(X, y)` into two disjoint parts before any training or preprocessing:

- **Training set (`X_train`, `y_train`):** used to fit preprocessing parameters and learn model weights.
- **Test set (`X_test`, `y_test`):** locked away until evaluation so it simulates unseen future data.

Shuffling row **indices** (not `X` and `y` separately) with a fixed `seed` keeps every `(X[i], y[i])` pair aligned and makes your split 100% reproducible.

<!-- page -->

## Worked Trace: Seeded Index Split on 5 Rows

Suppose we have 5 rows (`indices = [0, 1, 2, 3, 4]`), `test_ratio = 0.4`, and `seed = 42`:

1. Create `indices = list(range(5))` -> `[0, 1, 2, 3, 4]`.
2. Shuffle in place with `random.Random(42).shuffle(indices)`:
   - Result: `[3, 1, 2, 4, 0]`.
3. Compute `n_test = int(5 * 0.4) = 2`.
4. Slice:
   - `test_idx = indices[:2]` -> `[3, 1]`
   - `train_idx = indices[2:]` -> `[2, 4, 0]`
5. Gather matching rows from `X` and `y` using those index lists.

```python
import random

def train_test_split(X, y, test_ratio=0.2, seed=42):
    indices = list(range(len(X)))
    random.Random(seed).shuffle(indices)
    n_test = int(len(X) * test_ratio)
    test_idx = indices[:n_test]
    train_idx = indices[n_test:]
    X_train = [X[i] for i in train_idx]
    X_test = [X[i] for i in test_idx]
    y_train = [y[i] for i in train_idx]
    y_test = [y[i] for i in test_idx]
    return (X_train, X_test, y_train, y_test)

X = [[10], [20], [30], [40], [50]]
y = [1, 2, 3, 4, 5]
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_ratio=0.4, seed=42)
print(X_te, y_te)  # [[40], [20]] [4, 2]
print(X_tr, y_tr)  # [[30], [50], [10]] [3, 5, 1]
```

<!-- page -->

## Protecting the Test Set

**Watch out:**
- **Shuffling `X` and `y` separately:** Calling `shuffle(X)` and `shuffle(y)` independently scrambles the labels so `X[i]` no longer matches `y[i]`. Always shuffle a shared `indices` list.
- **Tuning on the test set:** Repeatedly tweaking features or hyperparameters until your test score goes up leaks test-set information into your design choices, producing an overly optimistic score.
- **Using global `random.seed()`:** Using a local `random.Random(seed)` instance avoids mutating Python's global RNG state.

## Key Points
- Always split into train and test sets before fitting scalers, imputers, or models.
- Shuffle a list of row indices with `random.Random(seed)` so `(X[i], y[i])` stay paired and reproducible.
- The test set measures **generalization** to unseen data — never inspect or tune on it during training.
