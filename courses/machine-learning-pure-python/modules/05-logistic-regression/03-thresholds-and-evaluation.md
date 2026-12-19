# Moving the Decision Threshold & Evaluating

A trained logistic regression model outputs calibrated probabilities `p`, not hard `0/1` answers. By default we predict `1` when `p >= 0.5`, yet `0.5` is only one operating point.

Moving the **decision threshold** `t` lets you tune the precision-recall trade-off without retraining the model:
- **Raising `t` (e.g. `0.5 -> 0.85`):** fewer items qualify as positive -> fewer false alarms (**higher precision**), but more missed positives (**lower recall**).
- **Lowering `t` (e.g. `0.5 -> 0.25`):** more items qualify as positive -> more true positives caught (**higher recall**), but more false alarms (**lower precision**).

<!-- page -->

## Worked Hand-Trace: Sweeping Thresholds for Best F1

Take 5 validation examples with `y_true = [1, 1, 0, 1, 0]` and predicted probabilities `probs = [0.9, 0.7, 0.6, 0.4, 0.2]`. Test three candidate thresholds `[0.3, 0.5, 0.8]`:

| Threshold `t` | Predictions (`p >= t`) | `TP, FP, FN` | Precision | Recall | F1 |
| --- | --- | --- | --- | --- | --- |
| `0.3` | `[1, 1, 1, 1, 0]` | `3, 1, 0` | `3/4 = 0.7500` | `3/3 = 1.0000` | **`0.8571`** |
| `0.5` | `[1, 1, 1, 0, 0]` | `2, 1, 1` | `2/3 = 0.6667` | `2/3 = 0.6667` | `0.6667` |
| `0.8` | `[1, 0, 0, 0, 0]` | `1, 0, 2` | `1/1 = 1.0000` | `1/3 = 0.3333` | `0.5000` |

Here `t = 0.3` wins with `F1 = 0.8571`. Notice how raising `t` to `0.8` pushed precision to `1.0` while cutting recall to `0.3333`.

```python
def best_f1_threshold(y_true, probs, thresholds):
    best_t, best_f1 = thresholds[0], -1.0
    for t in thresholds:
        preds = [1 if p >= t else 0 for p in probs]
        tp = sum(1 for y, pr in zip(y_true, preds) if y == 1 and pr == 1)
        fp = sum(1 for y, pr in zip(y_true, preds) if y == 0 and pr == 1)
        fn = sum(1 for y, pr in zip(y_true, preds) if y == 1 and pr == 0)
        prec = tp / (tp + fp) if (tp + fp) else 0.0
        rec = tp / (tp + fn) if (tp + fn) else 0.0
        f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) else 0.0
        if f1 > best_f1:
            best_t, best_f1 = t, f1
    return (best_t, best_f1)

t, score = best_f1_threshold([1, 1, 0, 1, 0], [0.9, 0.7, 0.6, 0.4, 0.2], [0.3, 0.5, 0.8])
print(t, round(score, 4))  # 0.3 0.8571
```

<!-- page -->

## Threshold Tuning Discipline

**Watch out:**
- **Tuning `t` on the test set:** Choosing the threshold that maximizes F1 on `X_test` leaks test information into your pipeline. Select `t` on a validation split (or cross-validation), then evaluate once on `X_test`.
- **Tie-breaking:** Using strict `if f1 > best_f1:` guarantees that ties deterministically keep the first threshold in `thresholds`.

## Key Points
- Raising the threshold generally increases precision and decreases recall; lowering it does the opposite.
- Sweeping candidate thresholds lets you pick the operating point that maximizes F1 (or meets a target recall).
- Always pick the threshold without peeking at the final test set.
