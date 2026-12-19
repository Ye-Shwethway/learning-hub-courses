# Softmax

When a network classifies an input into 3 or more mutually exclusive classes, its final linear layer produces raw scores called **logits** (for example `[2.0, 1.0, 0.1]`). **Softmax** turns any list of logits into a clean probability distribution that sums to `1.0`:

```python
m = max(logits)
exps = [math.exp(z - m) for z in logits]
total = sum(exps)
probs = [e / total for e in exps]
```

## Why We Subtract `max(logits)`

Mathematically, shifting every logit by the same constant `-m` cancels out in the numerator and denominator. Numerically, it is essential: `math.exp(1000)` raises `OverflowError`, whereas `math.exp(1000 - 1002)` is a tiny, completely safe float!
