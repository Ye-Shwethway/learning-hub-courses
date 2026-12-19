# Moving the Decision Threshold & Evaluating

Because logistic regression outputs continuous probabilities, you do **not** have to stick with `0.5`:

- **Lowering the threshold** (e.g. `0.3`) predicts positive more often → **higher recall**, usually lower precision.
- **Raising the threshold** (e.g. `0.8`) predicts positive only when very confident → **higher precision**, usually lower recall.
