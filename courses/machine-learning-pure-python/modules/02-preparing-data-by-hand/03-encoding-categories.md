# Label Encoding & One-Hot Encoding by Hand

Mathematical models only accept numbers, not strings like `'red'`, `'green'`, or `'blue'`. Converting text categories into numbers is called **encoding**, and there are two standard ways to do it:

- **Label encoding:** maps each unique category (in sorted order) to an integer `0, 1, 2, ...`. Great for target labels `y` or truly ordered categories (`'low' < 'medium' < 'high'`).
- **One-hot encoding:** replaces a single categorical column with a binary `0/1` vector of length `len(categories)`, with a single `1` at the matching category's slot and `0` elsewhere.

<!-- page -->

## Worked Trace: Encoding 4 Colour Values

Take `values = ['red', 'blue', 'green', 'blue']` and `categories = ['blue', 'green', 'red']`:

1. **Label encoding** (sorted unique values -> `{'blue': 0, 'green': 1, 'red': 2}`):
   - `'red'` -> `2`, `'blue'` -> `0`, `'green'` -> `1`, `'blue'` -> `0`
   - Result: `[2, 0, 1, 0]`
2. **One-hot encoding** against `['blue', 'green', 'red']`:

| Input value | `'blue'` slot | `'green'` slot | `'red'` slot | Vector |
| --- | --- | --- | --- | --- |
| `'red'` | 0 | 0 | 1 | `[0, 0, 1]` |
| `'blue'` | 1 | 0 | 0 | `[1, 0, 0]` |
| `'green'` | 0 | 1 | 0 | `[0, 1, 0]` |
| `'yellow'` (unseen) | 0 | 0 | 0 | `[0, 0, 0]` |

```python
def label_encode(values):
    mapping = {v: i for i, v in enumerate(sorted(set(values)))}
    return (mapping, [mapping[v] for v in values])

def one_hot_encode(values, categories):
    return [[1 if v == cat else 0 for cat in categories] for v in values]

print(label_encode(["red", "blue", "green", "blue"]))
# ({'blue': 0, 'green': 1, 'red': 2}, [2, 0, 1, 0])
print(one_hot_encode(["red", "blue", "yellow"], ["blue", "green", "red"]))
# [[0, 0, 1], [1, 0, 0], [0, 0, 0]]
```

<!-- page -->

## Choosing the Right Encoding

**Watch out:**
- **Fake ordering from label encoding:** If you label-encode `'blue'=0, 'green'=1, 'red'=2` and feed that column into linear regression or k-NN, the model assumes `'red'` is twice `'green'` and farther from `'blue'` than `'green'` is. Use **one-hot encoding** for unordered (nominal) input features.
- **Unseen test categories:** A category that never appeared in training should cleanly map to all `0`s in one-hot encoding rather than crashing with `ValueError`.

## Key Points
- `label_encode` maps sorted unique values to `0, 1, 2, ...` and is ideal for target classes or ordinal data.
- `one_hot_encode` creates a `0/1` indicator vector per known category so unordered features carry no false numeric ranking.
- Unseen categories during transform safely produce an all-zero vector.
