# Precision, Recall & F1 Score by Hand

To measure a classifier honestly on imbalanced data, we derive three metrics from `TP`, `FP`, and `FN`:

- **Precision:** `TP / (TP + FP)` — of everything the model flagged as positive, what fraction was truly positive? (Penalizes false alarms.)
- **Recall:** `TP / (TP + FN)` — of all actual positives, what fraction did the model catch? (Penalizes missed positives.)
- **F1 score:** `2 * (precision * recall) / (precision + recall)` — the harmonic mean of precision and recall. F1 is high only when **both** precision and recall are high.

<!-- page -->

## Worked Hand-Trace: Precision, Recall & F1 on 6 Rows

Take `y_true = [1, 1, 1, 1, 0, 0]` and `y_pred = [1, 1, 0, 0, 1, 0]`:

1. **Count the four buckets:**
   - `TP = 2` (rows 0, 1)
   - `FN = 2` (rows 2, 3 — missed positives)
   - `FP = 1` (row 4 — false alarm)
   - `TN = 1` (row 5)
2. **Compute metrics:**
   ```text
   precision = 2 / (2 + 1) = 2 / 3 = 0.6667
   recall    = 2 / (2 + 2) = 2 / 4 = 0.5000
   f1        = 2 * (0.6667 * 0.5000) / (0.6667 + 0.5000)
             = 0.6667 / 1.1667 = 4 / 7 = 0.5714
   ```

Notice how F1 (`0.5714`) stays closer to the weaker of the two scores (`0.5000`) than a plain arithmetic average (`0.5833`) would.

```python
def classification_metrics(y_true, y_pred):
    tp = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 1)
    fp = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 1)
    fn = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 0)
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = (2 * precision * recall / (precision + recall)) if (precision + recall) > 0 else 0.0
    return {"precision": precision, "recall": recall, "f1": f1}

res = classification_metrics([1, 1, 1, 1, 0, 0], [1, 1, 0, 0, 1, 0])
print({k: round(v, 4) for k, v in res.items()})
# {'precision': 0.6667, 'recall': 0.5, 'f1': 0.5714}
```

<!-- page -->

## Zero Denominators & Trade-Offs

**Watch out:**
- **Zero-division when a model predicts all `0`s:** If `TP + FP == 0` (no positive predictions at all), precision's denominator is `0`! Always guard `TP + FP`, `TP + FN`, and `precision + recall` to return `0.0` instead of crashing.
- **Choosing between precision and recall:** For serious safety faults or cancer screening where missing a real case (`FN`) is costly, prioritize **recall**. For spam filters where blocking a real email (`FP`) is painful, prioritize **precision**.

## Key Points
- Precision measures how trustworthy positive predictions are (`TP / (TP + FP)`).
- Recall measures how many real positives you caught (`TP / (TP + FN)`).
- F1 is the harmonic mean of precision and recall — great as a single summary metric on imbalanced tasks.
- Guard all three denominators against zero by returning `0.0`.
