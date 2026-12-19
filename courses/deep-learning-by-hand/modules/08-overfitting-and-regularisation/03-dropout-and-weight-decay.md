# Dropout and Weight Decay

Besides stopping early, two regularisation techniques actively prevent hidden units from memorizing noise:

1. **Inverted Dropout (training only):** randomly zero out each activation with probability `drop_rate`, and scale the surviving activations up by **`1 / (1 - drop_rate)`** so the expected sum stays unchanged. At evaluation time (`training = False`), **turn dropout completely off** and pass activations through untouched.
2. **L2 Weight Decay:** add `0.5 * weight_decay * sum(w^2)` to the loss, which adds `weight_decay * W[j][i]` to every weight gradient (shrinking large weights toward zero without touching biases):

```text
W_new[j][i] = W[j][i] - lr * (dW[j][i] + weight_decay * W[j][i])
```

<!-- page -->

## Worked Trace: Inverted Dropout & L2 Update

1. **Inverted dropout** on `activations = [0.4, 0.8, 0.6, 1.0]` with `drop_rate = 0.5` (`scale = 1 / 0.5 = 2.0`):
   - Surviving entries are doubled (`0.4 → 0.8`, `1.0 → 2.0`); dropped entries become `0.0`.
   - With `training = False`: returns `[0.4, 0.8, 0.6, 1.0]` unchanged!
2. **L2 weight decay** on `W = [[2.0, -1.0]]`, `dW = [[0.2, -0.4]]`, `lr = 0.1`, `weight_decay = 0.5`:
   - `l2_penalty = 0.5 * 0.5 * (4.0 + 1.0) = 1.25`.
   - `W_new[0][0] = 2.0 - 0.1 * (0.2 + 0.5 * 2.0) = 2.0 - 0.12 = 1.88`.
   - `W_new[0][1] = -1.0 - 0.1 * (-0.4 + 0.5 * (-1.0)) = -1.0 + 0.09 = -0.91`.

```python
import random

def apply_dropout(activations, drop_rate, training, seed=42):
    if not training or drop_rate == 0.0:
        return list(activations)
    rng = random.Random(seed)
    scale = 1.0 / (1.0 - drop_rate)
    return [0.0 if rng.random() < drop_rate else a * scale for a in activations]

def l2_penalty(W, weight_decay):
    return 0.5 * weight_decay * sum(w * w for row in W for w in row)

def l2_update(W, dW, lr, weight_decay):
    return [
        [w - lr * (g + weight_decay * w) for w, g in zip(w_row, g_row)]
        for w_row, g_row in zip(W, dW)
    ]

print(apply_dropout([0.4, 0.8, 0.6, 1.0], 0.5, training=False))
print(l2_penalty([[2.0, -1.0]], 0.5))                          # 1.25
print(l2_update([[2.0, -1.0]], [[0.2, -0.4]], 0.1, 0.5))       # [[1.88, -0.91]]
```

<!-- page -->

## Evaluation & Bias Traps

**Watch out:**
- **Leaving dropout ON at test time:** Dropping neurons randomly during evaluation adds random noise to predictions and lowers accuracy. Always set `training = False` when scoring validation or test data!
- **Applying weight decay to biases:** Penalize `W` only, never `b`, so the network can freely shift its baseline output.

## Key Points
- Inverted dropout zeroes activations with probability `drop_rate` and divides survivors by `(1 - drop_rate)` during training; it is turned completely off at evaluation time.
- L2 weight decay adds `weight_decay * W` to each weight gradient, gently shrinking large weights to curb overfitting.
