# One Neuron, Three Activations

To train multi-layer networks with calculus, we replace the flat step function with a smooth, differentiable **activation function** `f(z)`. Three activations power almost all neural networks:

- **Sigmoid:** `1.0 / (1.0 + exp(-z))` — squashes any real number into `(0, 1)`. Ideal for binary probabilities.
- **Tanh:** `math.tanh(z)` — squashes into `(-1, 1)`, centered at `0`.
- **ReLU (Rectified Linear Unit):** `max(0.0, z)` — outputs `0.0` for negative `z` and `z` unchanged for positive `z`. Fast and does not saturate for positive inputs.

A single neuron computes `z = w · x + b` (`(1×d)·(d×1) → (1×1)`) and then applies `a = activation(z)`.

<!-- page -->

## Worked Hand-Trace: Three Activations on the Same Pre-Activation

Compute `z` for `x = [1.0, 2.0]`, `w = [0.5, -0.5]`, `b = 0.5`:
- `z = (0.5)(1.0) + (-0.5)(2.0) + 0.5 = 0.5 - 1.0 + 0.5 = 0.0`.

Now compare all three activations across `z = -2.0, 0.0, +2.0`:

| `z` | `sigmoid(z)` | `tanh_act(z)` | `relu(z)` |
| --- | --- | --- | --- |
| `-2.0` | `0.1192` | `-0.9640` | `0.0000` |
| `0.0` | `0.5000` | `0.0000` | `0.0000` |
| `+2.0` | `0.8808` | `+0.9640` | `2.0000` |

```python
import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z)) if z >= 0 else math.exp(z) / (1.0 + math.exp(z))

def tanh_act(z):
    return math.tanh(z)

def relu(z):
    return z if z > 0.0 else 0.0

def neuron_forward(x, weights, bias, activation="sigmoid"):
    z = sum(w * xi for w, xi in zip(weights, x)) + bias
    if activation == "sigmoid":
        return sigmoid(z)
    if activation == "tanh":
        return tanh_act(z)
    if activation == "relu":
        return relu(z)
    raise ValueError(f"Unknown activation: {activation}")

for z in (-2.0, 0.0, 2.0):
    print(z, round(sigmoid(z), 4), round(tanh_act(z), 4), relu(z))
```

<!-- page -->

## The Dead ReLU Trap

**Watch out:**
- **Dead ReLU:** Suppose a ReLU neuron has `w = [-2.0, -1.0], b = -1.0` and every training row is positive (`[1.0, 1.0]` gives `z = -4.0`; `[2.0, 3.0]` gives `z = -8.0`). Because `z < 0` on **every** training row, `relu(z) = 0.0` and its local derivative is `0.0` on every row. That neuron's gradient is `0.0` forever — it can never recover or update again!
- **Sigmoid overflow:** For `z = -1000`, `math.exp(-z)` overflows; split `z >= 0` vs `z < 0` as shown above.

## Key Points
- Smooth activations replace the hard step so gradients can flow through neurons.
- `sigmoid` maps to `(0, 1)`, `tanh` to `(-1, 1)`, and `relu` to `[0, +inf)`.
- Watch for dead ReLU neurons whose pre-activation stays negative on every input.
