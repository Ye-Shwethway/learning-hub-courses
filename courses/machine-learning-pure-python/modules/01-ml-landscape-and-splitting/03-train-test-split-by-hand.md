# Writing `train_test_split` by Hand

If you evaluate a model on the exact same examples it memorized during training, even a terrible lookup table scores 100%.

To measure how well a model **generalises** to unseen data, hold out a **test set** before doing any fitting or tuning — and leave it untouched until final evaluation.

```python
import random

def train_test_split(X, y, test_ratio=0.2, seed=42):
    indices = list(range(len(X)))
    random.Random(seed).shuffle(indices)
    n_test = max(1, int(len(X) * test_ratio))
    test_idx = indices[:n_test]
    train_idx = indices[n_test:]
    return (
        [X[i] for i in train_idx],
        [X[i] for i in test_idx],
        [y[i] for i in train_idx],
        [y[i] for i in test_idx],
    )
```

Using a dedicated `random.Random(seed)` instance keeps splits reproducible without disturbing global random state.
