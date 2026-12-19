# Weight Initialisation

Before epoch 1 starts, every weight matrix `W` needs starting numbers. You might be tempted to set all weights to `0.0` (just like we did for linear regression). In a multi-neuron neural network, **all-zero (or all-equal) initialisation is a fatal bug called the symmetry trap**.

To break symmetry while keeping activations neither vanishing nor exploding, we use **Glorot (Xavier) uniform initialisation** for a layer of shape `(fan_out × fan_in)`:

```text
limit = sqrt(6.0 / (fan_in + fan_out))
W[j][i] ~ Uniform(-limit, +limit)
```

<!-- page -->

## Worked Hand-Trace: Zero-Init Symmetry vs Glorot Random Init

Run 1 batch step on `xs = [[0.0, 1.0], [1.0, 0.0]]`, `ys = [1.0, 1.0]`, `b1 = [0.0, 0.0]`, `W2 = [[0.5, 0.5]]`, `b2 = [0.0]`, `lr = 0.5`:

1. **All-zero init `W1 = [[0.0, 0.0], [0.0, 0.0]]` `(2×2)`:**
   - Forward on both rows: `z1 = [0.0, 0.0]` → `h = [0.5, 0.5]` (hidden unit 0 and hidden unit 1 are **identical**!).
   - Output: `z2 = 0.5*0.5 + 0.5*0.5 = 0.5`, `out = 0.622459`, `dz2 = -0.088723`.
   - Hidden gradients: `dz1[0] = 0.5 * (-0.088723) * 0.25 = -0.011090`, and `dz1[1] = -0.011090` (**identical!**).
   - After update: **`W1[0] = [0.002773, 0.002773]`** and **`W1[1] = [0.002773, 0.002773]`**!
   - Even after 10,000 epochs, both neurons remain exact clones of each other — you wasted half your network!
2. **Glorot uniform init (`fan_in=2, fan_out=2, seed=42`, `limit = sqrt(6/4) = 1.2247`):**
   - `W1_init = [[0.3415, -1.1635], [-0.5511, -0.6780]]` `(2×2)` — rows start distinct, receive different gradients, and specialize into different features!

```python
import math
import random

def glorot_uniform(fan_in, fan_out, seed=42):
    rng = random.Random(seed)
    limit = math.sqrt(6.0 / (fan_in + fan_out))
    return [[rng.uniform(-limit, limit) for _ in range(fan_in)] for _ in range(fan_out)]

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z)) if z >= 0 else math.exp(z) / (1.0 + math.exp(z))

def one_step_W1(W1):
    xs, ys = [[0.0, 1.0], [1.0, 0.0]], [1.0, 1.0]
    b1, W2, b2, lr = [0.0, 0.0], [[0.5, 0.5]], [0.0], 0.5
    gW1 = [[0.0, 0.0], [0.0, 0.0]]
    for x, y in zip(xs, ys):
        h = [sigmoid(sum(w * xi for w, xi in zip(r, x)) + b) for r, b in zip(W1, b1)]
        out = sigmoid(sum(w * hi for w, hi in zip(W2[0], h)) + b2[0])
        dz2 = (out - y) * out * (1.0 - out)
        for j in range(2):
            dz1 = W2[0][j] * dz2 * h[j] * (1.0 - h[j])
            for i in range(2):
                gW1[j][i] += dz1 * x[i]
    return [[W1[j][i] - lr * gW1[j][i] / len(xs) for i in range(2)] for j in range(2)]

z_after = one_step_W1([[0.0, 0.0], [0.0, 0.0]])
print([[round(v, 6) for v in r] for r in z_after], z_after[0] == z_after[1])
g_init = glorot_uniform(2, 2, seed=42)
g_after = one_step_W1(g_init)
print(g_after[0] == g_after[1])  # False
```

<!-- page -->

## Symmetry & Scaling Traps

**Watch out:**
- **All-zero OR all-equal weights:** Setting every weight to `0.5` causes the exact same symmetry trap as `0.0` — every hidden neuron computes identical outputs and gets identical gradients forever.
- **Biases CAN start at `0.0`:** Because random weights already break symmetry, initialising biases to `0.0` is completely safe and standard.
- **Matrix shape order:** `glorot_uniform(fan_in, fan_out)` returns **`fan_out` rows of length `fan_in`** (`(fan_out × fan_in)`), matching our dense layer convention `W · x`.

## Key Points
- Never initialise hidden-layer weights to all zeros or all equal values — symmetry keeps all neurons identical forever.
- Glorot uniform draws weights from `[-sqrt(6 / (fan_in + fan_out)), +sqrt(6 / (fan_in + fan_out))]` with shape `(fan_out × fan_in)`.
- Use a local `random.Random(seed)` so initialisation is deterministic and reproducible.
