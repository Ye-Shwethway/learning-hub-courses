# Confusion Matrix & Why Accuracy Can Lie

For binary classification (`0` = negative, `1` = positive), every prediction falls into one of four buckets called the **confusion matrix**:

| | Predicted `1` | Predicted `0` |
| --- | --- | --- |
| **Actual `1`** | **TP** (True Positive) | **FN** (False Negative — missed positive) |
| **Actual `0`** | **FP** (False Positive — false alarm) | **TN** (True Negative) |

**Accuracy** is the fraction of all predictions that were right:

```text
accuracy = (TP + TN) / (TP + FP + FN + TN)
```

<!-- page -->

## Worked Hand-Trace: Why Accuracy Lies on Imbalanced Data

Suppose you inspect **100 factory parts** where **1 part is defective (`1`)** and **99 parts are fine (`0`)**. A useless detector that blindly outputs `0` for every part produces:

- `TP = 0` (caught 0 of the 1 defects)
- `FP = 0` (0 false alarms)
- `FN = 1` (missed the 1 real defect!)
- `TN = 99` (correctly called 99 good parts good)
- `accuracy = (0 + 99) / 100 = 0.99` (**99% accuracy — with 0% of defects caught!**)

Now trace a balanced 6-row example: `y_true = [1, 1, 1, 0, 0, 0]`, `y_pred = [1, 1, 0, 1, 0, 0]`:
- Row 0 (`1, 1`) -> `TP`, Row 1 (`1, 1`) -> `TP`, Row 2 (`1, 0`) -> `FN`
- Row 3 (`0, 1`) -> `FP`, Row 4 (`0, 0`) -> `TN`, Row 5 (`0, 0`) -> `TN`
- Totals: `TP=2, FP=1, FN=1, TN=2`, `accuracy = 4 / 6 = 0.6667`.

```python
def confusion_counts(y_true, y_pred):
    tp = fp = fn = tn = 0
    for t, p in zip(y_true, y_pred):
        if t == 1 and p == 1:
            tp += 1
        elif t == 0 and p == 1:
            fp += 1
        elif t == 1 and p == 0:
            fn += 1
        else:
            tn += 1
    total = tp + fp + fn + tn
    acc = (tp + tn) / total if total else 0.0
    return {"tp": tp, "fp": fp, "fn": fn, "tn": tn, "accuracy": acc}

print(confusion_counts([1, 1, 1, 0, 0, 0], [1, 1, 0, 1, 0, 0]))
# {'tp': 2, 'fp': 1, 'fn': 1, 'tn': 2, 'accuracy': 0.6666666666666666}
```

<!-- page -->

## When Accuracy Is Dangerous

**Watch out:**
- **Rare-event imbalance:** Fraud, rare diseases, and hardware faults often occur in `< 2%` of rows. Always inspect `TP`, `FP`, and `FN` directly instead of trusting accuracy alone.
- **Swapping `FP` and `FN`:** Remember the second word is what the **model predicted**: False **Positive** means the model predicted `1` when actual was `0`; False **Negative** means the model predicted `0` when actual was `1`.

## Key Points
- The four confusion-matrix counts (`TP`, `FP`, `FN`, `TN`) break down *which kind* of mistakes a classifier makes.
- Accuracy `(TP + TN) / N` is misleading whenever one class is much rarer than the other.
- Always pair accuracy with per-class counts or precision/recall/F1 (next lesson).
