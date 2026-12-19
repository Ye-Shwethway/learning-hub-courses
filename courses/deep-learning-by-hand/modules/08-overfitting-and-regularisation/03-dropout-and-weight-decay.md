# Dropout and Weight Decay

Two workhorse regularisers prevent a network from relying on brittle, memorised weights:

## 1. Inverted Dropout (Train-Time Only)

During **training**, each hidden activation is randomly zeroed with probability `drop_rate`, and surviving activations are scaled up by `1.0 / (1.0 - drop_rate)` so the expected sum stays unchanged.

During **evaluation / inference** (`training=False`), dropout is turned **completely off** — every neuron stays active with its unmodified value!

## 2. L2 Weight Decay

Add a penalty `0.5 * weight_decay * sum(w^2)` to the loss. Its derivative is simply `weight_decay * w`, so each weight update gently pulls large weights back toward zero:

```python
w = w - lr * (dw + weight_decay * w)
```
