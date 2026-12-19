# Capstone Part 3: Evaluate & Choose the Winner

With predictions from multiple candidate models on the exact same `y_test`, Part 3 scores every model with **precision, recall, and F1**, picks the winning model by highest F1 (breaking ties alphabetically by model name), and formats a clean final summary.

Using F1 as the selection metric protects you against imbalanced datasets where accuracy alone could crown a model that misses real escalations.

<!-- page -->

## Worked End-to-End Mini-Pipeline (Part 3 of 3)

Suppose on a 4-ticket test split `y_test = [1, 1, 0, 0]`, our two models produce:
- `'logreg'`: `[1, 1, 0, 1]` -> `TP=2, FP=1, FN=0, TN=1` -> `accuracy = 3/4 = 0.75`, `precision = 2/3 = 0.6667`, `recall = 2/2 = 1.0000`, **`F1 = 0.8000`**.
- `'knn'`: `[1, 0, 0, 0]` -> `TP=1, FP=0, FN=1, TN=2` -> `accuracy = 3/4 = 0.75`, `precision = 1.0000`, `recall = 0.5000`, **`F1 = 0.6667`**.

Both models have the exact same `0.75` accuracy, yet F1 cleanly separates them: **`'logreg'` wins (`0.80` vs `0.67`)**!

```python
def compare_models(y_test, preds_by_name):
    scores = {}
    for name, preds in preds_by_name.items():
        tp = sum(1 for t, p in zip(y_test, preds) if t == 1 and p == 1)
        fp = sum(1 for t, p in zip(y_test, preds) if t == 0 and p == 1)
        fn = sum(1 for t, p in zip(y_test, preds) if t == 1 and p == 0)
        prec = tp / (tp + fp) if (tp + fp) else 0.0
        rec = tp / (tp + fn) if (tp + fn) else 0.0
        f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) else 0.0
        scores[name] = {"precision": prec, "recall": rec, "f1": f1}
    winner = min(scores.keys(), key=lambda n: (-scores[n]["f1"], n))
    return {"scores": scores, "winner": winner}

y_test = [1, 1, 0, 0]
res = compare_models(y_test, {"logreg": [1, 1, 0, 1], "knn": [1, 0, 0, 0]})
print(res["winner"], round(res["scores"]["logreg"]["f1"], 2))  # logreg 0.8
acc = sum(1 for t, p in zip(y_test, [1, 1, 0, 1]) if t == p) / len(y_test)
print(f"Accuracy: {acc:.2f}")
print(f"F1: {res['scores']['logreg']['f1']:.2f}")
```

<!-- page -->

## Sanity-Checking "Too Good to Be True" Results

**Watch out:**
- **Unexpected 100% test accuracy:** On a noisy real-world problem, a sudden `1.00` test score is almost never a miracle model — it is a bright red flag for **data leakage** (target column left inside `X`, duplicate rows appearing in both train and test, or fitting preprocessing before splitting). Audit your pipeline immediately before celebrating!
- **Formatting floats cleanly:** Use `f"{val:.2f}"` so `0.8` prints as `0.80` with consistent two-decimal precision.

## Key Points
- Score every candidate model on the exact same `y_test` with precision, recall, and F1.
- Pick the winner deterministically by `(-f1, model_name)` so ties break alphabetically.
- Treat suspiciously perfect test scores as a data-leakage alert, not automatic success.
