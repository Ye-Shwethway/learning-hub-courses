# Training a Softmax Network

Pairing a **softmax** output layer with **categorical cross-entropy** produces one of the cleanest gradients in all of deep learning:

```text
dL / dlogit_k = p_k - y_k     # predicted probability minus one-hot target!
```

Every messy quotient derivative from `softmax` cancels with `1 / p` from `-log(p)`. For a `D → H (sigmoid) → K (softmax)` network, every backward shape lines up cleanly:
- `dz2 = [p_k - y_k]` — shape **`(K×1)`**
- `dW2 = dz2 · h^T` — shape **`(K×1)·(1×H) → (K×H)`**
- `dh  = W2^T · dz2` — shape **`(H×K)·(K×1) → (H×1)`**
- `dz1 = [dh_j * h_j * (1 - h_j)]` — shape **`(H×1)`**
- `dW1 = dz1 · x^T` — shape **`(H×1)·(1×D) → (H×D)`**

<!-- page -->

## Worked Hand-Trace: One Softmax-Network Step (`2 → 2 → 3`)

Trace one sample `x = [1.0, 0.0]` `(2×1)`, true class `y = 1` (`one_hot = [0.0, 1.0, 0.0]`), `lr = 0.5`:
- `W1 = [[0.5, 0.0], [0.0, 0.5]]` `(2×2)`, `b1 = [0.0, 0.0]`
- `W2 = [[0.5, 0.0], [0.0, 0.5], [-0.5, 0.0]]` `(3×2)`, `b2 = [0.0, 0.0, 0.0]`

1. **Forward:**
   - Hidden (`(2×2)·(2×1) → (2×1)`): `z1 = [0.5, 0.0]` → `h = [0.6225, 0.5000]`
   - Logits (`(3×2)·(2×1) → (3×1)`): `z2 = [0.3112, 0.2500, -0.3112]`
   - Softmax `probs = [0.4021, 0.3782, 0.2197]`
   - Initial loss: `-log(0.3797) = 0.9684`
2. **Backward:**
   - `dz2 = probs - one_hot` `(3×1)`
   - `dW2 = dz2 · h^T` `(3×2)`
   - `dh = W2^T · dz2` `(2×3)·(3×1) → (2×1)`
   - `dz1 = [dh_j * h_j * (1 - h_j)]` `(2×1)`
   - `dW1 = dz1 · x^T` `(2×2)`
3. **Update (`lr = 0.5`):** new loss drops from **`0.9684`** to **`0.5524`** in a single step!

```python
import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z)) if z >= 0 else math.exp(z) / (1.0 + math.exp(z))

def softmax_ce_grad(logits, one_hot, eps=1e-12):
    m = max(logits)
    exps = [math.exp(z - m) for z in logits]
    s = sum(exps)
    probs = [e / s for e in exps]
    loss = -sum(y * math.log(min(max(p, eps), 1.0 - eps)) for p, y in zip(probs, one_hot))
    return loss, [p - y for p, y in zip(probs, one_hot)]

x, oh = [1.0, 0.0], [0.0, 1.0, 0.0]
W1, b1 = [[0.5, 0.0], [0.0, 0.5]], [0.0, 0.0]
W2, b2 = [[0.5, 0.0], [0.0, 0.5], [-0.5, 0.0]], [0.0, 0.0, 0.0]
h = [sigmoid(sum(w * xi for w, xi in zip(r, x)) + b) for r, b in zip(W1, b1)]
logits = [sum(w * hi for w, hi in zip(r, h)) + b for r, b in zip(W2, b2)]
loss0, dz2 = softmax_ce_grad(logits, oh)
# One step (lr=0.5)
lr = 0.5
dh = [sum(W2[k][j] * dz2[k] for k in range(3)) for j in range(2)]
dz1 = [dh[j] * h[j] * (1.0 - h[j]) for j in range(2)]
W2 = [[W2[k][j] - lr * dz2[k] * h[j] for j in range(2)] for k in range(3)]
b2 = [b2[k] - lr * dz2[k] for k in range(3)]
W1 = [[W1[j][i] - lr * dz1[j] * x[i] for i in range(2)] for j in range(2)]
b1 = [b1[j] - lr * dz1[j] for j in range(2)]
h1 = [sigmoid(sum(w * xi for w, xi in zip(r, x)) + b) for r, b in zip(W1, b1)]
loss1, _ = softmax_ce_grad([sum(w * hi for w, hi in zip(r, h1)) + b for r, b in zip(W2, b2)], oh)
print(round(loss0, 4), round(loss1, 4))  # 0.9684 0.5524
```

<!-- page -->

## Multiclass Backprop Shape Traps

**Watch out:**
- **Forgetting the sum over all `K` classes in `dh[j]`:** Unlike a 1-output binary network, hidden unit `j` feeds into **all `K` output logits**, so `dh[j] = sum(W2[k][j] * dz2[k] for k in range(K))` (`(H×K)·(K×1) → (H×1)`). Summing only `k = 0` drops the other classes' error signals!

## Key Points
- Softmax + categorical cross-entropy gives `dL/dlogit_k = p_k - y_k` directly.
- Hidden gradient `dh = W2^T · dz2` sums contributions from all `K` output units.
- Verify every matrix shape: `dW2` is `(K×H)`, `dh` is `(H×1)`, `dW1` is `(H×D)`.
