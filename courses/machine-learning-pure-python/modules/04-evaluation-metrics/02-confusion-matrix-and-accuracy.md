# Confusion Matrix & Why Accuracy Can Lie

For binary classification (`0` = negative, `1` = positive), every prediction falls into one of four cells:

- **TP** (true positive): actual `1`, predicted `1`
- **FP** (false positive): actual `0`, predicted `1`
- **FN** (false negative): actual `1`, predicted `0`
- **TN** (true negative): actual `0`, predicted `0`

$$\text{Accuracy} = \frac{\text{TP} + \text{TN}}{\text{TP} + \text{FP} + \text{FN} + \text{TN}}$$

**Why accuracy can mislead:** If only 2% of transactions are fraudulent, a dummy model that predicts `0` for *every* transaction achieves **98% accuracy** while catching **zero** fraud!
