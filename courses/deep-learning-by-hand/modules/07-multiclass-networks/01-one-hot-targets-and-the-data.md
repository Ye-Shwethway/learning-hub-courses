# One-Hot Targets and the Data

When classifying into `K` classes (e.g. `0, 1, 2`), the network outputs a vector of `K` probabilities `(K×1)`. To compute categorical cross-entropy against an integer class label `label`, we convert `label` into a **one-hot vector** of length `K`: `1.0` at index `label` and `0.0` everywhere else.

Before training, always inspect **`class_counts(labels, num_classes)`** to verify whether your classes are balanced or imbalanced.

<!-- page -->

## Worked Trace: One-Hot Encoding & Class Counts

Take `labels = [0, 2, 1, 2]` with `num_classes = 3`:
- `to_one_hot(0, 3)` → `[1.0, 0.0, 0.0]`
- `to_one_hot(2, 3)` → `[0.0, 0.0, 1.0]`
- `to_one_hot(1, 3)` → `[0.0, 1.0, 0.0]`
- `to_one_hot(2, 3)` → `[0.0, 0.0, 1.0]`
- `class_counts([0, 2, 1, 2], 3)` → `[1, 1, 2]` (class 0 has 1, class 1 has 1, class 2 has 2).

```python
def to_one_hot(label, num_classes):
    return [1.0 if i == label else 0.0 for i in range(num_classes)]

def encode_dataset(labels, num_classes):
    return [to_one_hot(lbl, num_classes) for lbl in labels]

def class_counts(labels, num_classes):
    counts = [0] * num_classes
    for lbl in labels:
        counts[lbl] += 1
    return counts

print(encode_dataset([0, 2, 1, 2], 3))
print(class_counts([0, 2, 1, 2], 3))  # [1, 1, 2]
```

<!-- page -->

## Label Indexing Traps

**Watch out:**
- **1-based labels (`1, 2, 3`) instead of 0-based (`0, 1, 2`):** Passing `label = 3` when `num_classes = 3` produces an all-zero one-hot vector (or raises `IndexError` in `class_counts`). Always map classes to `0 .. num_classes - 1`.

## Key Points
- One-hot encoding turns an integer label `c` into a length-`K` float vector with `1.0` at `c` and `0.0` elsewhere.
- `class_counts` reveals class balance before you start training.
