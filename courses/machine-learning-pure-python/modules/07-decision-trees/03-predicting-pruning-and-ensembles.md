# Predicting with a Tree, Pruning & Ensembles

Once `build_tree` returns a nested dict, predicting for a new row `x` is a simple walk from the root down to a leaf:

- While `not node['leaf']`: move to `node['left']` if `x[node['feature']] <= node['threshold']`, otherwise move to `node['right']`.
- Return `node['label']` at the leaf.

A single deep tree has **high variance**: changing a few training rows can change the root split and reshape the entire tree. Two practical fixes solve this:
1. **Pruning / depth limits (`max_depth`):** stop splitting early so leaves summarize groups of rows instead of memorizing single outliers.
2. **Random Forests (ensembles):** train many trees on **bootstrap samples** (random draws with replacement) and, at each split, restrict each tree to a **random subset of features**. Averaging or voting across diverse trees dramatically cuts variance.

<!-- page -->

## Worked Trace: Walking a 2-Level Decision Tree

Take this fitted tree on 2 features `[hours_studied, attendance_pct]`:

```python
tree = {
    "leaf": False, "feature": 0, "threshold": 3.0,
    "left": {"leaf": True, "label": 0},
    "right": {
        "leaf": False, "feature": 1, "threshold": 70.0,
        "left": {"leaf": True, "label": 0},
        "right": {"leaf": True, "label": 1},
    },
}
```

Trace two unseen students:
- `x_a = [2.5, 95.0]`: root checks `2.5 <= 3.0` (True -> `left`) -> reaches leaf -> predicts **`0`**.
- `x_b = [4.0, 85.0]`: root checks `4.0 <= 3.0` (False -> `right`) -> checks `85.0 <= 70.0` (False -> `right`) -> reaches leaf -> predicts **`1`**.

```python
def predict_tree(tree, x):
    node = tree
    while not node["leaf"]:
        if x[node["feature"]] <= node["threshold"]:
            node = node["left"]
        else:
            node = node["right"]
    return node["label"]

print(predict_tree(tree, [2.5, 95.0]))  # 0
print(predict_tree(tree, [4.0, 85.0]))  # 1
```

<!-- page -->

## Tree & Ensemble Pitfalls

**Watch out:**
- **Using `<` instead of `<=` at prediction time:** `build_tree` routed `row[f] <= threshold` to `'left'`. Using strict `<` in `predict_tree` silently sends boundary points down the wrong branch!
- **Forgetting feature subsampling in Random Forests:** Bootstrap sampling alone still lets one dominant feature win the root split in almost every tree; randomizing the candidate feature subset per split is what makes forest trees genuinely diverse.

## Key Points
- `predict_tree` follows `left` (`<= threshold`) or `right` (`> threshold`) until it hits `'leaf': True`.
- Setting `max_depth` prevents trees from memorizing training noise.
- Random Forests combine bootstrap sampling with random feature subsets per split to reduce variance.
