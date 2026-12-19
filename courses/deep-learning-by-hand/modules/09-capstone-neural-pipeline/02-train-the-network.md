# Train the Network

Part 2 wires everything you built into `train_capstone_mlp` for our **`2 → 4 (sigmoid) → 3 (softmax)`** architecture:
- Hidden layer: `W1` `(4×2)` · `x` `(2×1)` + `b1` `(4×1)` → `h` `(4×1)`
- Output layer: `W2` `(3×4)` · `h` `(4×1)` + `b2` `(3×1)` → `logits` `(3×1)` → `softmax` `(3×1)`
- Regularisation: L2 `weight_decay` applied to `W1` and `W2` only (never `b1` or `b2`).
- Monitoring: record mean cross-entropy `train_losses` and `val_losses` after every epoch.

<!-- page -->

## Worked Capstone Run: Real Numbers from Epoch 1 to Epoch 150

Running our actual `train_capstone_mlp` code below on 6 standardised 2D training points (3 classes, 2 per class) and 3 validation points (`lr = 1.0`, `weight_decay = 0.001`, `epochs = 150`) produces:

| Checkpoint | `train_loss` | `val_loss` | What is happening |
| --- | --- | --- | --- |
| **Epoch 1 (first step)** | `1.0631` | `1.0634` | Near random 3-class baseline (`ln(3) = 1.0986`) |
| **Epoch 75 (middle)** | `0.0469` | `0.0470` | Hidden layer separates all 3 clusters cleanly |
| **Epoch 150 (final)** | `0.0221` | `0.0220` | Confident predictions; `predict_classes(X_val) == [0, 1, 2]` (100%!) |

```python
import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z)) if z >= 0 else math.exp(z) / (1.0 + math.exp(z))

def softmax(logits):
    m = max(logits)
    exps = [math.exp(z - m) for z in logits]
    s = sum(exps)
    return [e / s for e in exps]

def ce_loss_batch(X, y, W1, b1, W2, b2, eps=1e-12):
    total = 0.0
    for x, cls in zip(X, y):
        h = [sigmoid(sum(w * xi for w, xi in zip(r, x)) + b) for r, b in zip(W1, b1)]
        p = softmax([sum(w * hi for w, hi in zip(r, h)) + b for r, b in zip(W2, b2)])
        total += -math.log(min(max(p[cls], eps), 1.0 - eps))
    return total / len(X)

def train_capstone_mlp(X_train, y_train, X_val, y_val, W1, b1, W2, b2, lr, epochs, weight_decay=0.0):
    W1 = [list(r) for r in W1]; b1 = list(b1)
    W2 = [list(r) for r in W2]; b2 = list(b2)
    n, H, D, K = len(X_train), len(W1), len(W1[0]), len(W2)
    tr_hist, va_hist = [], []
    for _ in range(epochs):
        gW1 = [[0.0] * D for _ in range(H)]; gb1 = [0.0] * H
        gW2 = [[0.0] * H for _ in range(K)]; gb2 = [0.0] * K
        for x, cls in zip(X_train, y_train):
            h = [sigmoid(sum(w * xi for w, xi in zip(r, x)) + b) for r, b in zip(W1, b1)]
            p = softmax([sum(w * hi for w, hi in zip(r, h)) + b for r, b in zip(W2, b2)])
            dz2 = [p[k] - (1.0 if k == cls else 0.0) for k in range(K)]
            for k in range(K):
                gb2[k] += dz2[k]
                for j in range(H):
                    gW2[k][j] += dz2[k] * h[j]
            for j in range(H):
                dh = sum(W2[k][j] * dz2[k] for k in range(K))
                dz1 = dh * h[j] * (1.0 - h[j])
                gb1[j] += dz1
                for i in range(D):
                    gW1[j][i] += dz1 * x[i]
        W1 = [[W1[j][i] - lr * (gW1[j][i] / n + weight_decay * W1[j][i]) for i in range(D)] for j in range(H)]
        b1 = [b1[j] - lr * (gb1[j] / n) for j in range(H)]
        W2 = [[W2[k][j] - lr * (gW2[k][j] / n + weight_decay * W2[k][j]) for j in range(H)] for k in range(K)]
        b2 = [b2[k] - lr * (gb2[k] / n) for k in range(K)]
        tr_hist.append(ce_loss_batch(X_train, y_train, W1, b1, W2, b2))
        va_hist.append(ce_loss_batch(X_val, y_val, W1, b1, W2, b2))
    return W1, b1, W2, b2, tr_hist, va_hist

def predict_classes(X, W1, b1, W2, b2):
    preds = []
    for x in X:
        h = [sigmoid(sum(w * xi for w, xi in zip(r, x)) + b) for r, b in zip(W1, b1)]
        logits = [sum(w * hi for w, hi in zip(r, h)) + b for r, b in zip(W2, b2)]
        preds.append(max(range(len(logits)), key=lambda k: logits[k]))
    return preds

X_tr = [[-1.2, -1.0], [-0.9, -1.1], [0.0, 1.3], [0.2, 1.1], [1.1, -0.8], [1.3, -1.0]]
y_tr = [0, 0, 1, 1, 2, 2]
X_va = [[-1.0, -0.9], [0.1, 1.2], [1.2, -0.9]]
y_va = [0, 1, 2]
W1 = [[0.3, -0.4], [-0.2, 0.5], [0.4, 0.2], [-0.3, -0.3]]
b1 = [0.0, 0.0, 0.0, 0.0]
W2 = [[0.2, -0.3, 0.4, -0.1], [-0.2, 0.4, -0.1, 0.3], [0.3, -0.1, -0.3, 0.2]]
b2 = [0.0, 0.0, 0.0]
W1, b1, W2, b2, trh, vah = train_capstone_mlp(X_tr, y_tr, X_va, y_va, W1, b1, W2, b2, 1.0, 150, 0.001)
print("ep1:", round(trh[0], 4), round(vah[0], 4))
print("ep75:", round(trh[74], 4), round(vah[74], 4))
print("ep150:", round(trh[-1], 4), round(vah[-1], 4))
print("val preds:", predict_classes(X_va, W1, b1, W2, b2))
```

<!-- page -->

## Capstone Training Traps

**Watch out:**
- **Applying `weight_decay` to `b1` / `b2`:** Only `W1` and `W2` get `+ weight_decay * W` inside the update.
- **Forgetting `argmax` works directly on logits:** Because `softmax` is strictly increasing, `argmax(logits)` gives the exact same predicted class as `argmax(softmax(logits))` without extra exponentiation.

## Key Points
- `train_capstone_mlp` combines forward pass, softmax + cross-entropy backprop, L2 weight decay on weights only, and per-epoch train/val loss tracking.
- Always check that initial loss starts near `ln(K)` (`≈ 1.10` for 3 classes) and drops cleanly on both train and validation splits.
