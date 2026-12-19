# Reading the Hidden Layer

Why did adding just two hidden neurons make XOR trivial? Because a neural network does **representation learning**: the hidden layer maps raw inputs `x` `(2×1)` into a new hidden vector `h` `(2×1)` where the two classes become **linearly separable**.

Once `h` is computed, the final output neuron computes a single linear score:

```text
z_out = W2[0][0] * h0 + W2[0][1] * h1 + b2[0]     # (1×2)·(2×1) → (1×1)
```

If `z_out < 0` for `(0, 0)` and `(1, 1)` while `z_out > 0` for `(0, 1)` and `(1, 0)`, then the output neuron has separated XOR with **one straight line in hidden space**!

<!-- page -->

## Worked Trace: Inspecting `h` and `z_out`

Using explicit XOR weights `W1 = [[5.0, 5.0], [-5.0, -5.0]]`, `b1 = [-2.5, 7.5]` (hidden unit 0 ≈ OR, hidden unit 1 ≈ NAND) and `W2 = [[6.0, 6.0]]`, `b2 = [-9.0]`:

| Raw `(x_0, x_1)` | `h = [h0 (OR), h1 (NAND)]` | `z_out = 6*h0 + 6*h1 - 9` | Sign of `z_out` |
| --- | --- | --- | --- |
| `(0, 0)` | `[0.0759, 0.9994]` | `-2.548` | **`< 0`** (class 0) |
| `(0, 1)` | `[0.9241, 0.9241]` | `+2.090` | **`> 0`** (class 1) |
| `(1, 0)` | `[0.9241, 0.9241]` | `+2.090` | **`> 0`** (class 1) |
| `(1, 1)` | `[0.9994, 0.0759]` | `-2.548` | **`< 0`** (class 0) |

```python
import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z)) if z >= 0 else math.exp(z) / (1.0 + math.exp(z))

def hidden_representations(xs, W1, b1):
    return [[sigmoid(sum(w * xi for w, xi in zip(r, x)) + b) for r, b in zip(W1, b1)] for x in xs]

def hidden_separates_xor(W1, b1, W2, b2):
    xs = [[0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [1.0, 1.0]]
    hs = hidden_representations(xs, W1, b1)
    zs = [W2[0][0] * h[0] + W2[0][1] * h[1] + b2[0] for h in hs]
    return zs[0] < 0 and zs[3] < 0 and zs[1] > 0 and zs[2] > 0

W1, b1 = [[5.0, 5.0], [-5.0, -5.0]], [-2.5, 7.5]
W2, b2 = [[6.0, 6.0]], [-9.0]
print(hidden_separates_xor(W1, b1, W2, b2))  # True
```

<!-- page -->

## Interpreting Hidden Features

**Watch out:**
- **Checking `sigmoid(z_out)` vs `z_out`:** `sigmoid(z_out) > 0.5` is mathematically identical to `z_out > 0.0`, and `sigmoid(z_out) < 0.5` is identical to `z_out < 0.0`. Inspecting `z_out` directly shows the linear margin in hidden space!

## Key Points
- Hidden layers re-represent raw inputs so the final layer can separate classes with a single linear boundary.
- `hidden_representations` lets you inspect the exact coordinates `[h0, h1]` learned by the hidden layer.
- `z_out < 0` on class 0 and `z_out > 0` on class 1 proves linear separability in hidden space.
