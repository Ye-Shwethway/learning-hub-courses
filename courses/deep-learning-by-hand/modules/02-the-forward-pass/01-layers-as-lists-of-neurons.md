# Layers as Lists of Neurons

A **dense layer** is simply a list of neurons that all read the exact same input vector `x`. If `x` has `in_dim` numbers and the layer has `out_dim` neurons:

- Weight matrix `W` has shape **`(out_dim × in_dim)`** — one weight list per neuron.
- Bias vector `b` has shape **`(out_dim × 1)`** — one bias per neuron.
- Matrix-vector product `z = W · x + b` has shape **`(out_dim × in_dim) · (in_dim × 1) → (out_dim × 1)`**.

Applying the layer's activation (`'relu'`, `'sigmoid'`, `'tanh'`, or `'linear'`) element-wise to `z` produces the layer's output list of length `out_dim`.

<!-- page -->

## Worked Hand-Trace: 2-Neuron Sigmoid Layer

Take `x = [1.0, 0.0]` `(2×1)`, `W = [[0.0, 1.0], [1.0, 1.0]]` `(2×2)`, and `b = [0.0, -1.0]` `(2×1)`.
Shape check: `(2×2) · (2×1) → (2×1)`.

| Neuron `j` | Row `W[j]` | `z_j = W[j]·x + b[j]` | `sigmoid(z_j)` |
| --- | --- | --- | --- |
| 0 | `[0.0, 1.0]` | `0.0*1.0 + 1.0*0.0 + 0.0 = 0.0` | `0.500` |
| 1 | `[1.0, 1.0]` | `1.0*1.0 + 1.0*0.0 - 1.0 = 0.0` | `0.500` |

```python
import math

def apply_act(z, activation):
    if activation == "relu":
        return z if z > 0.0 else 0.0
    if activation == "sigmoid":
        return 1.0 / (1.0 + math.exp(-z)) if z >= 0 else math.exp(z) / (1.0 + math.exp(z))
    if activation == "tanh":
        return math.tanh(z)
    if activation == "linear":
        return z
    raise ValueError(activation)

def dense_layer_forward(x, weights, biases, activation="relu"):
    return [
        apply_act(sum(wi * xi for wi, xi in zip(w_row, x)) + b, activation)
        for w_row, b in zip(weights, biases)
    ]

out = dense_layer_forward([1.0, 0.0], [[0.0, 1.0], [1.0, 1.0]], [0.0, -1.0], "sigmoid")
for v in out:
    print(f"{v:.3f}")  # 0.500, 0.500
```

<!-- page -->

## The #1 Beginner Crash: Shape Mismatch

**Watch out:**
- **Inner dimensions must match:** Multiplying `W` of shape **`(2×3)`** by `x` of shape **`(2×1)`** is invalid because `3 != 2` — each neuron expects `3` inputs, yet `x` only has `2`! In Python, `zip(w_row, x)` will not even raise an error — it will silently drop the 3rd weight and produce wrong numbers! Always check `(out_dim × in_dim) · (in_dim × 1)` before coding.

## Key Points
- A dense layer stores `W` as `(out_dim × in_dim)` (one row per neuron) and `b` as length `out_dim`.
- `W · x + b` transforms shape `(in_dim × 1)` into `(out_dim × 1)`.
- Always verify inner dimensions match (`len(W[0]) == len(x)`) to avoid silent `zip` truncation.
