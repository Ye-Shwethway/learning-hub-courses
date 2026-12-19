# A Hidden Layer Solves XOR

Adding a single 2-unit sigmoid hidden layer (`2 → 2 → 1`) completely solves XOR! With `W1` `(2×2)` and `W2` `(1×2)`, backpropagation automatically discovers two hidden detectors (roughly an OR-like unit and an AND-like unit) and combines them at the output neuron.

<!-- page -->

## Worked Hand-Trace: Full `2 → 2 → 1` XOR Forward Pass for All 4 Inputs

After training a `2 → 2 → 1` sigmoid MLP on XOR with `lr = 2.0` for `3000` epochs from `W1 = [[0.8, -0.7], [-0.9, 0.6]]`, `b1 = [0.0, 0.0]`, `W2 = [[0.7, -0.8]]`, `b2 = [0.0]`, inspect every hidden unit `[h0, h1]` and output `out`:

| Input `(x_0, x_1)` | Hidden `h0` | Hidden `h1` | Output `out` | Pred (`>= 0.5`) | True `y` |
| --- | --- | --- | --- | --- | --- |
| `(0, 0)` | `0.027` | `0.067` | `0.047` | **`0`** | `0` |
| `(0, 1)` | `0.000` | `0.892` | `0.958` | **`1`** | `1` |
| `(1, 0)` | `0.931` | `0.000` | `0.961` | **`1`** | `1` |
| `(1, 1)` | `0.030` | `0.050` | `0.042` | **`0`** | `0` |

**Look at the hidden column `(h0, h1)`:** the hidden layer moved `(0, 0)` and `(1, 1)` right next to each other near `(0.03, 0.06)`, while pushing `(0, 1)` to `(0.00, 0.89)` and `(1, 0)` to `(0.93, 0.00)`! Now one straight line in `(h0, h1)` space separates them effortlessly — **100% accuracy (`4/4`)**!

```python
import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z)) if z >= 0 else math.exp(z) / (1.0 + math.exp(z))

def train_xor_mlp(W1, b1, W2, b2, lr, epochs):
    xs = [[0.0, 0.0], [0.0, 1.0], [1.0, 0.0], [1.0, 1.0]]
    ys = [0.0, 1.0, 1.0, 0.0]
    W1 = [list(r) for r in W1]; b1 = list(b1)
    W2 = [list(r) for r in W2]; b2 = list(b2)
    for _ in range(epochs):
        gW1 = [[0.0, 0.0], [0.0, 0.0]]; gb1 = [0.0, 0.0]
        gW2 = [[0.0, 0.0]]; gb2 = [0.0]
        for x, y in zip(xs, ys):
            h = [sigmoid(sum(w * xi for w, xi in zip(r, x)) + b) for r, b in zip(W1, b1)]
            out = sigmoid(sum(w * hi for w, hi in zip(W2[0], h)) + b2[0])
            dz2 = (out - y) * out * (1.0 - out)
            gb2[0] += dz2
            for j in range(2):
                gW2[0][j] += dz2 * h[j]
                dz1 = W2[0][j] * dz2 * h[j] * (1.0 - h[j])
                gb1[j] += dz1
                for i in range(2):
                    gW1[j][i] += dz1 * x[i]
        W1 = [[W1[j][i] - lr * gW1[j][i] / 4 for i in range(2)] for j in range(2)]
        b1 = [b1[j] - lr * gb1[j] / 4 for j in range(2)]
        W2 = [[W2[0][j] - lr * gW2[0][j] / 4 for j in range(2)]]
        b2 = [b2[0] - lr * gb2[0] / 4]
    preds = []
    for x in xs:
        h = [sigmoid(sum(w * xi for w, xi in zip(r, x)) + b) for r, b in zip(W1, b1)]
        preds.append(sigmoid(sum(w * hi for w, hi in zip(W2[0], h)) + b2[0]))
    return W1, b1, W2, b2, preds

W1, b1, W2, b2, preds = train_xor_mlp([[0.8, -0.7], [-0.9, 0.6]], [0.0, 0.0], [[0.7, -0.8]], [0.0], 2.0, 3000)
print([round(p, 3) for p in preds])
```

<!-- page -->

## Why XOR Needs Enough Epochs & Asymmetric Init

**Watch out:**
- **Too few epochs or tiny `lr`:** Sigmoid XOR sits on a flat plateau early in training; with `lr = 0.05` and only 100 epochs, predictions stay near `0.5`. Using `lr = 1.0–2.0` for `2000–3000` epochs crosses the plateau cleanly.
- **Zero-init trap revisited:** Starting `W1` at all zeros collapses both hidden units into one neuron and XOR fails again!

## Key Points
- A `2 → 2 → 1` sigmoid network solves XOR with 100% accuracy using the exact same batch backprop loop from Module 05.
- The hidden layer transforms the 4 inputs into new coordinates `[h0, h1]` where `(0, 0)` and `(1, 1)` cluster together.
- Always break symmetry with distinct initial weights and train long enough to clear the initial sigmoid plateau.
