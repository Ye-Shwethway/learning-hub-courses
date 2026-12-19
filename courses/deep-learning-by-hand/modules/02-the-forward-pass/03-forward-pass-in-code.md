# Forward Pass in Code

Hardcoding `W1, b1, W2, b2` breaks the moment you want 3 or 5 layers. Instead, represent any network as a list of layer dicts:

```text
layers = [
    {"W": W1, "b": b1, "activation": "relu"},
    {"W": W2, "b": b2, "activation": "sigmoid"},
]
```

A single `for layer in layers:` loop propagates `a` from input to output. To prepare for backpropagation (Module 04), `forward_with_cache(x, layers)` records two lists along the way:
- **`activations`**: starts with `[list(x)]`, then appends each layer's activated output `a` (length `L + 1`).
- **`zs`**: appends each layer's pre-activation list `z` (length `L`).

<!-- page -->

## Worked Trace: 2-Layer Network with Cache

Trace `x = [1.0, -1.0]` `(2×1)` through Layer 0 (`(2×2)·(2×1) → (2×1)`, ReLU) and Layer 1 (`(1×2)·(2×1) → (1×1)`, linear):

- `activations[0] = [1.0, -1.0]`
- Layer 0 (`W = [[1.0, 0.0], [0.0, 1.0]], b = [0.0, 0.0]`):
  - `zs[0] = [1.0, -1.0]`
  - `activations[1] = relu([1.0, -1.0]) = [1.0, 0.0]`
- Layer 1 (`W = [[2.0, 3.0]], b = [0.5]`):
  - `zs[1] = [2.0*1.0 + 3.0*0.0 + 0.5] = [2.5]`
  - `activations[2] = [2.5]`

```python
import math

def _act(z, name):
    if name == "relu": return z if z > 0.0 else 0.0
    if name == "sigmoid": return 1.0 / (1.0 + math.exp(-z)) if z >= 0 else math.exp(z) / (1.0 + math.exp(z))
    if name == "tanh": return math.tanh(z)
    return z

def forward_with_cache(x, layers):
    activations = [list(x)]
    zs = []
    a = list(x)
    for layer in layers:
        z = [sum(wi * ai for wi, ai in zip(row, a)) + b for row, b in zip(layer["W"], layer["b"])]
        a = [_act(zi, layer["activation"]) for zi in z]
        zs.append(z)
        activations.append(a)
    return activations, zs

layers = [
    {"W": [[1.0, 0.0], [0.0, 1.0]], "b": [0.0, 0.0], "activation": "relu"},
    {"W": [[2.0, 3.0]], "b": [0.5], "activation": "linear"},
]
acts, zs = forward_with_cache([1.0, -1.0], layers)
print(acts)  # [[1.0, -1.0], [1.0, 0.0], [2.5]]
print(zs)    # [[1.0, -1.0], [2.5]]
```

<!-- page -->

## Caching Discipline

**Watch out:**
- **Forgetting `activations[0] = list(x)`:** Backprop for layer `i` needs layer `i`'s *input*, which is `activations[i]`. Missing the initial `list(x)` shifts every index by one and crashes with `IndexError`.
- **Adjacent layer shape mismatch:** Layer `i`'s output length (`len(W_i)`) must equal Layer `i+1`'s input length (`len(W_{i+1}[0])`).

## Key Points
- Storing layers as `[{'W', 'b', 'activation'}, ...]` lets one loop run networks of any depth.
- `forward_with_cache` returns `(activations, zs)` where `len(activations) == len(layers) + 1` and `len(zs) == len(layers)`.
- Caching `zs` and `activations` during the forward pass is what makes backpropagation fast and clean.
