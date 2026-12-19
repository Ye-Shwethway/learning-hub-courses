# Epochs and the Learning Rate

One pass over the entire training dataset is called an **epoch**. Repeating `mlp_train_step` for `epochs` iterations and recording the batch loss after each step gives a `loss_history` curve that tells you whether the network is actually learning.

The **learning rate (`lr`)** is the single most sensitive hyperparameter in deep learning:
- **Too small:** loss creeps downward almost imperceptibly.
- **Workable:** loss drops smoothly and steadily.
- **Too large (diverging):** steps overshoot the valley, bouncing weights onto worse hills so the **loss goes UP** instead of down!

<!-- page -->

## Worked Hand-Trace: Three Learning Rates Side by Side

Run 5 epochs on `xs = [[1.0, 0.0], [0.0, 1.0]]`, `ys = [1.0, 0.0]` from `W1 = [[0.5, -0.5], [-0.5, 0.5]]`, `b1 = [0.0, 0.0]`, `W2 = [[0.5, -0.5]]`, `b2 = [0.0]` (initial loss `0.110178`):

| Learning rate | Epoch 1 loss | Epoch 3 loss | Epoch 5 loss | Verdict |
| --- | --- | --- | --- | --- |
| `lr = 0.01` | `0.110173` | `0.110161` | `0.110149` | **Too small** (barely moves) |
| `lr = 2.0` | `0.108965` | `0.106323` | `0.103385` | **Workable** (steady drop) |
| `lr = 800.0` | `0.000181` | `0.000181` | `0.000181` | Overshoots into flat saturation! |

Even more dramatically, on a simple quadratic `L(w) = 0.5 * (2*w - 2)^2` starting at `w = 0.0` (`L = 2.0`, `grad = 4*w - 4`):
- `lr = 0.01`: `L` drops `2.000 → 1.843 → 1.699` (too slow)
- `lr = 0.25`: `L` drops `2.000 → 0.000` (exact!)
- `lr = 0.60`: `L` climbs **`2.000 → 3.920 → 7.683 → 15.059`** (diverging upward!)

```python
import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z)) if z >= 0 else math.exp(z) / (1.0 + math.exp(z))

def mlp_batch_loss(xs, ys, W1, b1, W2, b2):
    return sum(
        0.5 * (sigmoid(sum(w * hi for w, hi in zip(W2[0], [sigmoid(sum(ww * xi for ww, xi in zip(r, x)) + b) for r, b in zip(W1, b1)])) + b2[0]) - y) ** 2
        for x, y in zip(xs, ys)
    ) / len(xs)

def train_mlp(xs, ys, W1, b1, W2, b2, lr, epochs):
    W1 = [list(r) for r in W1]; b1 = list(b1)
    W2 = [list(r) for r in W2]; b2 = list(b2)
    hist = []
    n = len(xs)
    for _ in range(epochs):
        gW1 = [[0.0] * len(W1[0]) for _ in W1]; gb1 = [0.0] * len(b1)
        gW2 = [[0.0] * len(W2[0])]; gb2 = [0.0]
        for x, y in zip(xs, ys):
            h = [sigmoid(sum(w * xi for w, xi in zip(r, x)) + b) for r, b in zip(W1, b1)]
            out = sigmoid(sum(w * hi for w, hi in zip(W2[0], h)) + b2[0])
            dz2 = (out - y) * out * (1.0 - out)
            gb2[0] += dz2
            for j in range(len(h)):
                gW2[0][j] += dz2 * h[j]
                dz1 = W2[0][j] * dz2 * h[j] * (1.0 - h[j])
                gb1[j] += dz1
                for i in range(len(x)):
                    gW1[j][i] += dz1 * x[i]
        W1 = [[W1[j][i] - lr * gW1[j][i] / n for i in range(len(W1[0]))] for j in range(len(W1))]
        b1 = [b1[j] - lr * gb1[j] / n for j in range(len(b1))]
        W2 = [[W2[0][j] - lr * gW2[0][j] / n for j in range(len(W2[0]))]]
        b2 = [b2[0] - lr * gb2[0] / n]
        hist.append(mlp_batch_loss(xs, ys, W1, b1, W2, b2))
    return W1, b1, W2, b2, hist

xs, ys = [[1.0, 0.0], [0.0, 1.0]], [1.0, 0.0]
for lr in (0.01, 2.0):
    _, _, _, _, h = train_mlp(xs, ys, [[0.5, -0.5], [-0.5, 0.5]], [0.0, 0.0], [[0.5, -0.5]], [0.0], lr, 5)
    print(lr, [round(v, 6) for v in (h[0], h[2], h[4])])
w = 0.0
for step in range(3):
    w = w - 0.60 * (4.0 * w - 4.0)
    print(f"div step {step+1}: loss={round(0.5*(2*w-2)**2, 3)}")
```

<!-- page -->

## Divergence & Copy Traps

**Watch out:**
- **Learning-rate divergence:** When `lr` is too large (`0.60` above), loss climbs `2.000 → 3.920 → 7.683 → 15.059` instead of falling! Always inspect `loss_history` — if loss rises or oscillates wildly, cut `lr` by 5× or 10×.
- **Comparing learning rates on mutated weights:** When comparing `lr_slow` vs `lr_fast`, deep-copy `W1, b1, W2, b2` before each run so the second run does not start from the first run's trained weights.

## Key Points
- One **epoch** is one full pass over the training set; `loss_history` records loss after each epoch.
- Too small an `lr` crawls; too large an `lr` overshoots and diverges (loss climbs).
- Always train fresh copies of initial weights when comparing hyperparameters.
