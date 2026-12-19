# Evaluate and Report

Overall accuracy alone can hide a broken class. In Part 3, we report **three** diagnostics together in `evaluate_pipeline`:

- **`accuracy`:** overall fraction of correct predictions.
- **`per_class_recall`:** for each class `c`, `tp_c / total_true_c` (or `0.0` if class `c` has no true examples), plus **`macro_recall`** (the unweighted mean of all per-class recalls, giving rare classes equal voice!).
- **`confusion_matrix`:** the `(K × K)` grid `matrix[true][pred]`.

<!-- page -->

## Worked Trace: Accuracy vs Per-Class Recall on 9 Samples

Take `targets = [0, 0, 0, 0, 1, 1, 1, 2, 2]` and `preds = [0, 0, 0, 0, 1, 1, 0, 0, 0]`:
- Overall accuracy: `6 / 9 = 0.6667` (looks decent!).
- Per-class recall:
  - Class `0`: `4 / 4 = 1.0000`
  - Class `1`: `2 / 3 = 0.6667`
  - Class `2`: **`0 / 2 = 0.0000`** (completely failed on class 2!)
- `macro_recall = (1.0 + 0.6667 + 0.0) / 3 = 0.5556` — immediately exposes the silent class-2 collapse!

```python
def per_class_recall(preds, targets, num_classes):
    recalls = []
    for c in range(num_classes):
        total = sum(1 for t in targets if t == c)
        tp = sum(1 for p, t in zip(preds, targets) if t == c and p == c)
        recalls.append(tp / total if total > 0 else 0.0)
    return recalls

def evaluate_pipeline(preds, targets, num_classes):
    acc = sum(1 for p, t in zip(preds, targets) if p == t) / len(targets)
    recalls = per_class_recall(preds, targets, num_classes)
    mat = [[0] * num_classes for _ in range(num_classes)]
    for p, t in zip(preds, targets):
        mat[t][p] += 1
    return {"accuracy": acc, "macro_recall": sum(recalls) / num_classes, "confusion_matrix": mat}

res = evaluate_pipeline([0, 0, 0, 0, 1, 1, 0, 0, 0], [0, 0, 0, 0, 1, 1, 1, 2, 2], 3)
print(round(res["accuracy"], 4), round(res["macro_recall"], 4), res["confusion_matrix"])
```

<!-- page -->

## Zero-Support Class Guard

**Watch out:**
- **Empty class in a tiny validation split:** If `total_true_c == 0` for some class `c`, dividing `tp_c / total_true_c` raises `ZeroDivisionError`. Return `0.0` whenever `total == 0`.

## Key Points
- Reporting `accuracy`, `macro_recall`, and `confusion_matrix` together catches per-class failures that overall accuracy hides.
- `per_class_recall` guards `total == 0` with `0.0`.
- You have now built, verified, trained, regularised, and evaluated a complete multiclass neural network in pure Python!
