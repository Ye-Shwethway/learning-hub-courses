# Gini Impurity & Scoring a Candidate Split

A **decision tree** classifies rows by asking a sequence of simple yes/no questions like `x[0] <= 2.0`. To decide *which* question is best, a CART tree measures how mixed the class labels are using **Gini impurity**:

```text
gini(labels) = 1.0 - sum( (count_c / n)^2 )
```

- A **pure** node (all labels identical, e.g. `[1, 1, 1]`) has `gini = 1 - 1^2 = 0.0`.
- A 50/50 binary split (`[0, 0, 1, 1]`) has `gini = 1 - (0.5^2 + 0.5^2) = 0.5` (maximum impurity for 2 classes).

When a candidate split divides labels into `left` and `right`, its score is the **weighted average Gini impurity**:

```text
split_gini = (len(left) / total) * gini(left) + (len(right) / total) * gini(right)
```

The tree picks the split with the **lowest** weighted Gini impurity.

<!-- page -->

## Worked Hand-Trace: Comparing Two Candidate Splits

Take 4 training points `X = [[1], [2], [4], [5]]` with labels `y = [0, 0, 1, 1]`:

- **Candidate Split A (`x[0] <= 1`):**
  - `left = [0]` (`n = 1`): `gini(left) = 1 - (1/1)^2 = 0.0`
  - `right = [0, 1, 1]` (`n = 3`): `gini(right) = 1 - (1/3)^2 - (2/3)^2 = 1 - 1/9 - 4/9 = 4/9 = 0.4444`
  - Weighted score: `split_gini = (1/4) * 0.0 + (3/4) * 0.4444 = 0.3333`

- **Candidate Split B (`x[0] <= 2`):**
  - `left = [0, 0]` (`n = 2`): `gini(left) = 1 - (2/2)^2 = 0.0`
  - `right = [1, 1]` (`n = 2`): `gini(right) = 1 - (2/2)^2 = 0.0`
  - Weighted score: `split_gini = (2/4) * 0.0 + (2/4) * 0.0 = 0.0000`

Candidate B (`0.0000`) beats Candidate A (`0.3333`) and cleanly separates both classes!

```python
from collections import Counter

def gini_impurity(labels):
    n = len(labels)
    if n == 0:
        return 0.0
    counts = Counter(labels)
    return 1.0 - sum((c / n) ** 2 for c in counts.values())

def split_gini(left_labels, right_labels):
    total = len(left_labels) + len(right_labels)
    if total == 0:
        return 0.0
    return (
        (len(left_labels) / total) * gini_impurity(left_labels)
        + (len(right_labels) / total) * gini_impurity(right_labels)
    )

print(round(split_gini([0], [0, 1, 1]), 4))       # 0.3333
print(round(split_gini([0, 0], [1, 1]), 4))       # 0.0
```

<!-- page -->

## Empty Sides & Tie Awareness

**Watch out:**
- **Empty label lists:** Calling `gini_impurity([])` without checking `if n == 0: return 0.0` triggers `ZeroDivisionError`.
- **Unweighted averaging mistake:** Always weight `gini(left)` and `gini(right)` by `len(left)/total` and `len(right)/total`. An unweighted average treats a 1-row pure child as equally important as a 99-row messy child.

## Key Points
- A pure node has Gini impurity `0.0`; a 50/50 binary node has Gini impurity `0.5`.
- `split_gini` weights each child's impurity by its share of the rows.
- CART trees pick the `(feature, threshold)` pair with the lowest `split_gini`.
