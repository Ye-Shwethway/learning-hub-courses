# Softmax

When a network classifies into `K` mutually exclusive classes, its final linear layer produces `K` raw scores called **logits** `z = [z_0, ..., z_{K-1}]` (shape `(K×1)`). **Softmax** converts those logits into positive probabilities that sum to `1.0`:

```text
softmax(z)_k = exp(z_k) / sum_j exp(z_j)
```

For numerical safety, we always subtract `m = max(logits)` from every logit before exponentiating:

```text
softmax(z)_k = exp(z_k - m) / sum_j exp(z_j - m)
```

Because `exp(z_k - m) = exp(z_k) / exp(m)`, the common factor `1 / exp(m)` cancels cleanly between numerator and denominator — giving the **exact same probabilities**.

<!-- page -->

## Worked Hand-Trace: Softmax Computed Twice (Naive vs Max-Shifted)

Compute softmax for `logits = [1.0, 2.0, 3.0]` both ways:

1. **Naive (no shift):**
   - `exp(1) = 2.7183`, `exp(2) = 7.3891`, `exp(3) = 20.0855`
   - Sum `= 2.7183 + 7.3891 + 20.0855 = 30.1929`
   - Probabilities: `[2.7183/30.1929, 7.3891/30.1929, 20.0855/30.1929] = [0.0900, 0.2447, 0.6652]`
2. **Max-shifted (`m = 3.0`, shifted logits `[-2.0, -1.0, 0.0]`):**
   - `exp(-2) = 0.1353`, `exp(-1) = 0.3679`, `exp(0) = 1.0000`
   - Sum `= 0.1353 + 0.3679 + 1.0000 = 1.5032`
   - Probabilities: `[0.1353/1.5032, 0.3679/1.5032, 1.0000/1.5032] = [0.0900, 0.2447, 0.6652]`

Identical to every decimal place! Predicted class: `predict_class([1.0, 2.0, 3.0]) -> (2, 0.6652)`.

```python
import math

def softmax(logits):
    m = max(logits)
    exps = [math.exp(z - m) for z in logits]
    total = sum(exps)
    return [e / total for e in exps]

def predict_class(logits):
    probs = softmax(logits)
    best_i = max(range(len(probs)), key=lambda i: probs[i])
    return best_i, probs[best_i]

print([round(p, 4) for p in softmax([1.0, 2.0, 3.0])])          # [0.09, 0.2447, 0.6652]
print([round(p, 4) for p in softmax([1000.0, 1001.0, 1002.0])]) # [0.09, 0.2447, 0.6652]
```

<!-- page -->

## Softmax Overflow

**Watch out:**
- **`exp(1000)` overflows to `inf`:** Without the max-subtraction trick, calling `math.exp(1000.0)` raises `OverflowError: math range error` (or produces `inf / inf = nan`). Subtracting `max(logits)` shifts `[1000.0, 1001.0, 1002.0]` to `[-2.0, -1.0, 0.0]`, keeping every exponent `<= 0` and every `exp(...)` safely in `(0, 1]`.

## Key Points
- Softmax converts a `(K×1)` logit vector into a valid probability distribution summing to `1.0`.
- Always subtract `max(logits)` before `math.exp` — it yields the exact same probabilities with zero overflow.
- `predict_class` returns `(argmax_index, confidence)` from the softmax probabilities.
