# Precision, Recall & F1 Score by Hand

When positive cases are rare or mistakes have asymmetric costs, look past accuracy:

- **Precision** $= \frac{\text{TP}}{\text{TP} + \text{FP}}$ (*of everything we flagged positive, how many truly were?*)
- **Recall** $= \frac{\text{TP}}{\text{TP} + \text{FN}}$ (*of all true positives, how many did we catch?*)
- **F1** $= \frac{2 \cdot \text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$ (harmonic mean — high only when **both** precision and recall are high)

Return `0.0` whenever a denominator is `0`.
