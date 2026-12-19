# Backprop Through One Neuron

Extend the scalar chain to a multi-input sigmoid neuron with input `x` `(d×1)`, weights `w` `(1×d)`, and bias `b` (scalar). One backward pass produces **three** gradients:

- **`dW`** `(1×d)`: `[dL_dz * x_i for x_i in x]` — how to update each weight.
- **`db`** (scalar): `dL_dz` — how to update the bias.
- **`dx`** `(d×1)`: `[dL_dz * w_i for w_i in w]` — **the upstream gradient to pass to the previous layer!**

Even though raw training inputs `x` are never updated, in a multi-layer network `x` is the **output of the previous layer**, so `dx` is how earlier layers learn.

<!-- page -->

## Worked Hand-Trace: Full Backward Pass & Update on One Neuron

Take `x = [1.0, 2.0]` `(2×1)`, `w = [0.5, -0.5]` `(1×2)`, `b = 0.1`, `y = 1.0`, `lr = 0.5`:

1. **Forward (`(1×2)·(2×1) → (1×1)`):**
   - `z = (0.5)(1.0) + (-0.5)(2.0) + 0.1 = -0.4000`
   - `a = sigmoid(-0.4) = 0.401312`, `L = 0.5 * (0.401312 - 1.0)^2 = 0.179213`
2. **Local & upstream gradient:**
   - `dL/da = 0.401312 - 1.0 = -0.598688`
   - `da/dz = 0.401312 * 0.598688 = 0.240261`
   - `dL/dz = (-0.598688) * (0.240261) = -0.143841`
3. **Parameter & input gradients:**
   - `dW = dL/dz * x = [-0.143841, -0.287683]` `(1×2)`
   - `db = -0.143841`
   - `dx = dL/dz * w = [-0.071921, +0.071921]` `(2×1)`
4. **Update (`lr = 0.5`):**
   - `w_new = [0.571921, -0.356159]`, `b_new = 0.171921` → new `L = 0.123346` (down from `0.179213`!).

```python
import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z)) if z >= 0 else math.exp(z) / (1.0 + math.exp(z))

def neuron_backward(x, w, b, y):
    z = sum(wi * xi for wi, xi in zip(w, x)) + b
    a = sigmoid(z)
    dL_dz = (a - y) * a * (1.0 - a)
    dW = [dL_dz * xi for xi in x]
    db = dL_dz
    dx = [dL_dz * wi for wi in w]
    return dW, db, dx

dW, db, dx = neuron_backward([1.0, 2.0], [0.5, -0.5], 0.1, 1.0)
print([round(v, 6) for v in dW], round(db, 6), [round(v, 6) for v in dx])
```

<!-- page -->

## Keeping `dW` and `dx` Distinct

**Watch out:**
- **Swapping `x` and `w` in `dW` vs `dx`:** `dW` multiplies `dL_dz` by **`x`** (because `dz/dw_i = x_i`), whereas `dx` multiplies `dL_dz` by **`w`** (because `dz/dx_i = w_i`). Swapping them silently breaks multi-layer backprop — always check with `max_neuron_grad_diff`!

## Key Points
- A single neuron backward pass returns `(dW, db, dx)` with shapes matching `(w, b, x)`.
- `dx` is not used to change raw data — it becomes the upstream gradient for the layer before it.
- Verify every component of `(dW, db)` against central finite differences before stacking layers.
