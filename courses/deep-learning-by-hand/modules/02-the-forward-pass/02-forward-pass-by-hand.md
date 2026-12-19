# Forward Pass by Hand

Stacking two dense layers turns raw inputs into a **hidden representation** before the final output neuron makes a decision. In a **`2 → 2 → 1`** network:

1. **Hidden layer:** `W1` `(2×2)` times `x` `(2×1)` + `b1` `(2×1)` → `z1` `(2×1)` → `h = sigmoid(z1)` `(2×1)`.
2. **Output layer:** `W2` `(1×2)` times `h` `(2×1)` + `b2` `(1×1)` → `z2` `(1×1)` → `out = sigmoid(z2)` (scalar).

The hidden layer's job is to compute two **new learned features** `h = [h0, h1]` that make the final neuron's task easy.

<!-- page -->

## Worked Hand-Trace: Complete `2 → 2 → 1` Forward Pass

Trace `x = [1.0, 2.0]` `(2×1)` through:
- `W1 = [[0.5, -0.5], [1.0, 0.5]]` `(2×2)`, `b1 = [0.0, -1.0]` `(2×1)`
- `W2 = [[1.0, -1.0]]` `(1×2)`, `b2 = [0.5]` `(1×1)`

**Layer 1 — `(2×2)·(2×1) → (2×1)`:**
- Unit 0: `z1[0] = (0.5)(1.0) + (-0.5)(2.0) + 0.0 = -0.5000` → `h[0] = sigmoid(-0.5) = 0.3775`
- Unit 1: `z1[1] = (1.0)(1.0) + (0.5)(2.0) - 1.0 = +1.0000` → `h[1] = sigmoid(+1.0) = 0.7311`

**Layer 2 — `(1×2)·(2×1) → (1×1)`:**
- Output: `z2 = (1.0)(0.3775) + (-1.0)(0.7311) + 0.5 = +0.1465`
- Final output: `out = sigmoid(0.1465) = 0.5366`

```python
import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z)) if z >= 0 else math.exp(z) / (1.0 + math.exp(z))

def forward_2_2_1(x, W1, b1, W2, b2):
    h = [sigmoid(sum(w * xi for w, xi in zip(row, x)) + b) for row, b in zip(W1, b1)]
    z2 = sum(w * hi for w, hi in zip(W2[0], h)) + b2[0]
    return h, sigmoid(z2)

W1 = [[0.5, -0.5], [1.0, 0.5]]
b1 = [0.0, -1.0]
W2 = [[1.0, -1.0]]
b2 = [0.5]
h, out = forward_2_2_1([1.0, 2.0], W1, b1, W2, b2)
print([round(v, 4) for v in h], round(out, 4))  # [0.3775, 0.7311] 0.5366
```

<!-- page -->

## Passing Shapes Cleanly Between Layers

**Watch out:**
- **Passing raw `x` into `W2` by mistake:** Layer 2 takes the **hidden activations `h`**, not the raw input `x`. Even when `len(x) == len(h) == 2`, feeding `x` into `W2` bypasses the entire hidden layer!
- **Forgetting `b2[0]` vs `b2`:** `W2` is `(1×2)` (a list containing one weight row) and `b2` is `(1×1)` (a 1-element list), so index `W2[0]` and `b2[0]`.

## Key Points
- A `2 → 2 → 1` network chains `(2×2)·(2×1) → (2×1)` into `(1×2)·(2×1) → (1×1)`.
- Each hidden unit computes its pre-activation `z1[j]` and then its activation `h[j]`.
- The hidden vector `h` is a learned feature representation fed to the output neuron.
