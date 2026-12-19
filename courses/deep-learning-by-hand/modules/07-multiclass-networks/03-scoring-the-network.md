# Scoring the Network

After training a `K`-class network, convert each row's softmax probabilities into an integer prediction via `argmax`. Then evaluate with two complementary views:

- **`multiclass_accuracy(preds, targets)`:** overall fraction of exact matches (`preds[i] == targets[i]`).
- **`confusion_matrix(preds, targets, num_classes)`:** a `(K × K)` integer grid where `matrix[true][pred]` counts how many times true class `true` was predicted as `pred`. Diagonal entries `matrix[c][c]` are correct predictions; off-diagonal entries reveal exactly which classes get confused with each other.

<!-- page -->

## Worked Trace: 3-Class Confusion Matrix & Accuracy

Take 6 examples with `targets = [0, 0, 1, 1, 2, 2]` and `preds = [0, 1, 1, 1, 2, 0]`:
- Exact matches: indices `0, 2, 3, 4` → `multiclass_accuracy = 4 / 6 = 0.6667`.
- `3×3` confusion matrix (`row = true`, `col = pred`):

| True / Pred | `0` | `1` | `2` |
| --- | --- | --- | --- |
| **`0`** | `1` | `1` | `0` |
| **`1`** | `0` | `2` | `0` |
| **`2`** | `1` | `0` | `1` |

```python
def multiclass_accuracy(preds, targets):
    return sum(1 for p, t in zip(preds, targets) if p == t) / len(targets)

def confusion_matrix(preds, targets, num_classes):
    mat = [[0] * num_classes for _ in range(num_classes)]
    for p, t in zip(preds, targets):
        mat[t][p] += 1
    return mat

print(round(multiclass_accuracy([0, 1, 1, 1, 2, 0], [0, 0, 1, 1, 2, 2]), 4))  # 0.6667
print(confusion_matrix([0, 1, 1, 1, 2, 0], [0, 0, 1, 1, 2, 2], 3))
```

<!-- page -->

## Row/Column Convention Trap

**Watch out:**
- **Swapping `[true][pred]` to `[pred][true]`:** Always keep **rows = true class** and **columns = predicted class** (`mat[t][p] += 1`). Also build the matrix with `[[0] * K for _ in range(K)]` — never `[[0] * K] * K`, which aliases every row to the same list!

## Key Points
- `multiclass_accuracy` is the sum of the confusion matrix's diagonal divided by total rows.
- `confusion_matrix[true][pred]` pinpoints which pairs of classes the network confuses.
