# Backprop Through a Hidden Layer

Now chain two layers together (`2 → 2 → 1` sigmoid network with loss `L = 0.5 * (out - y)^2`). Every backward multiplication obeys a strict shape rule:

1. **Output layer (`W2` `(1×2)`, `h` `(2×1)`):**
   - `dz2 = (out - y) * out * (1 - out)` (scalar `(1×1)`)
   - `dW2 = [[dz2 * h_j for h_j in h]]` — shape `(1×1)·(1×2) → (1×2)`
   - `db2 = [dz2]` — shape `(1×1)`
2. **Pull gradient back into hidden layer (`W2^T · dz2`):**
   - `dh[j] = W2[0][j] * dz2` — shape **`(2×1)·(1×1) → (2×1)`**
   - `dz1[j] = dh[j] * h[j] * (1 - h[j])` — shape `(2×1)`
3. **Hidden layer parameters (`dz1 · x^T`):**
   - `dW1[j][i] = dz1[j] * x[i]` — shape **`(2×1)·(1×2) → (2×2)`**
   - `db1[j] = dz1[j]` — shape `(2×1)`

<!-- page -->

## Worked Hand-Trace: Hidden-Layer Gradients & Finite-Difference Check

Take `x = [1.0, 2.0]`, `y = 1.0`, `W1 = [[0.5, -0.5], [1.0, 0.5]]` `(2×2)`, `b1 = [0.0, -1.0]`, `W2 = [[1.0, -1.0]]` `(1×2)`, `b2 = [0.5]`:

1. **Forward (from Lesson 02-02):** `h = [0.377541, 0.731059]`, `out = 0.536555`.
2. **Output gradients:**
   - `dz2 = (0.536555 - 1.0) * 0.536555 * (1 - 0.536555) = -0.115241`
   - `dW2 = [[-0.043508, -0.084248]]` `(1×2)`, `db2 = [-0.115241]` `(1×1)`
3. **Hidden gradients (`(2×1)·(1×1) → (2×1)` then `(2×1)·(1×2) → (2×2)`):**
   - `dh = [1.0 * (-0.115241), -1.0 * (-0.115241)] = [-0.115241, +0.115241]`
   - `dz1 = [-0.115241 * 0.235004, +0.115241 * 0.196612] = [-0.027082, +0.022658]`
   - `dW1 = [[-0.027082, -0.054164], [+0.022658, +0.045316]]` `(2×2)`, `db1 = [-0.027082, +0.022658]`
4. **Lifelong debugging tool — finite-difference gradient check on `W1[0][0]` (`eps = 1e-5`):**
   - Analytic `dW1[0][0] = -0.0270820321`
   - `(L(W1[0][0] + 1e-5) - L(W1[0][0] - 1e-5)) / (2e-5) = -0.0270820321`
   - Absolute difference: **`~1.5e-12`** (agreement to ~12 digits!).

```python
import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z)) if z >= 0 else math.exp(z) / (1.0 + math.exp(z))

def mlp_loss(x, y, W1, b1, W2, b2):
    h = [sigmoid(sum(w * xi for w, xi in zip(row, x)) + b) for row, b in zip(W1, b1)]
    out = sigmoid(sum(w * hi for w, hi in zip(W2[0], h)) + b2[0])
    return 0.5 * (out - y) ** 2

def mlp_backward(x, y, W1, b1, W2, b2):
    h = [sigmoid(sum(w * xi for w, xi in zip(row, x)) + b) for row, b in zip(W1, b1)]
    out = sigmoid(sum(w * hi for w, hi in zip(W2[0], h)) + b2[0])
    dz2 = (out - y) * out * (1.0 - out)
    dW2 = [[dz2 * hi for hi in h]]
    db2 = [dz2]
    dz1 = [W2[0][j] * dz2 * h[j] * (1.0 - h[j]) for j in range(len(h))]
    dW1 = [[dz1[j] * xi for xi in x] for j in range(len(h))]
    db1 = list(dz1)
    return dW1, db1, dW2, db2

W1, b1 = [[0.5, -0.5], [1.0, 0.5]], [0.0, -1.0]
W2, b2 = [[1.0, -1.0]], [0.5]
dW1, db1, dW2, db2 = mlp_backward([1.0, 2.0], 1.0, W1, b1, W2, b2)
eps = 1e-5
W1p = [[W1[0][0] + eps, W1[0][1]], W1[1]]
W1m = [[W1[0][0] - eps, W1[0][1]], W1[1]]
num = (mlp_loss([1.0, 2.0], 1.0, W1p, b1, W2, b2) - mlp_loss([1.0, 2.0], 1.0, W1m, b1, W2, b2)) / (2 * eps)
print(round(dW1[0][0], 6), round(num, 6), f"{abs(dW1[0][0] - num):.2e}")
```

<!-- page -->

## Why Gradient Checking Never Leaves Your Toolkit

**Watch out:**
- **Shape bugs in `dW1`:** `dW1` must have shape `(hidden_dim × in_dim)` — outer loop over hidden units `j`, inner loop over input features `i` (`dz1[j] * x[i]`). Transposing `i` and `j` silently corrupts every weight update when `hidden_dim == in_dim == 2`!
- **Never skip gradient checking:** If your analytic gradient differs from `(L(w+eps) - L(w-eps))/(2*eps)` by more than `1e-7`, stop immediately — there is a math or indexing bug in your backward pass.

## Key Points
- Hidden-layer backprop pulls `dz2` backward through `W2^T` (`(H×1)·(1×1) → (H×1)`), multiplies by `h*(1-h)`, and forms `dW1 = dz1 · x^T` (`(H×1)·(1×D) → (H×D)`).
- Every gradient matrix must match the exact shape of its corresponding parameter matrix.
- Central finite-difference checking (`eps = 1e-5`) verifies analytic backprop to `~1e-9` or better.
