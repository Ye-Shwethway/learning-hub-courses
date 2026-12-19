# A Neuron That Learns

Now give a single sigmoid neuron a loss function `L = 0.5 * (a - y)^2`. Because both the loss and `sigmoid` are smooth, we can compute the exact derivative of `L` with respect to every weight and the bias:

```text
delta   = (a - y) * a * (1.0 - a)
dL/dw_i = delta * x_i
dL/db   = delta
```

To **reduce** the loss, gradient descent moves in the **opposite** direction of the gradient:
- If `dL/dw > 0`, increasing `w` increases loss, so we **decrease** `w` (`w = w - lr * dL/dw`).
- If `dL/dw < 0`, subtracting a negative increases `w`.

<!-- page -->

## Worked Hand-Trace: One Sigmoid Learning Step

Take `x = [1.0, 1.0]`, target `y = 1.0`, `weights = [0.0, 0.0]`, `bias = 0.0`, `lr = 0.5`:

1. **Forward:** `z = 0.0` -> `a = sigmoid(0.0) = 0.5000`, initial `L = 0.5 * (0.5 - 1.0)^2 = 0.1250`.
2. **Gradient (`delta`):**
   ```text
   delta = (0.5 - 1.0) * 0.5 * (1.0 - 0.5) = (-0.5) * 0.25 = -0.1250
   dL/dw = [-0.1250 * 1.0, -0.1250 * 1.0] = [-0.1250, -0.1250]
   dL/db = -0.1250
   ```
3. **Update (`lr = 0.5`):**
   ```text
   w_new = [0.0 - 0.5*(-0.125), 0.0 - 0.5*(-0.125)] = [0.0625, 0.0625]
   b_new = 0.0 - 0.5*(-0.125) = 0.0625
   ```
4. **Verify:** New `z = 0.1875` -> `a = 0.5467` -> new `L = 0.1027` (down from `0.1250`!).

```python
import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z)) if z >= 0 else math.exp(z) / (1.0 + math.exp(z))

def neuron_step(x, y, weights, bias, lr):
    z = sum(w * xi for w, xi in zip(weights, x)) + bias
    a = sigmoid(z)
    delta = (a - y) * a * (1.0 - a)
    new_w = [w - lr * delta * xi for w, xi in zip(weights, x)]
    new_b = bias - lr * delta
    return new_w, new_b

w1, b1 = neuron_step([1.0, 1.0], 1.0, [0.0, 0.0], 0.0, 0.5)
print(w1, b1)  # [0.0625, 0.0625] 0.0625
```

<!-- page -->

## Vanishing Gradients in Deep Sigmoid Chains

**Watch out:**
- **Vanishing gradients:** The sigmoid derivative `a * (1 - a)` has a maximum value of **`0.25`** (when `a = 0.5`) and shrinks toward `0` whenever `|z|` is large. Multiply that derivative across 4 stacked sigmoid layers and the gradient shrinks by at least **`0.25^4 = 0.0039` (`≈ 0.004`)** — over 250× smaller at the first layer! That is why deep networks prefer ReLU in hidden layers.

## Key Points
- For sigmoid + squared error, `delta = (a - y) * a * (1 - a)`, `dL/dw_i = delta * x_i`, and `dL/db = delta`.
- Gradient descent always subtracts `lr * grad` to step downhill.
- Sigmoid's maximum slope of `0.25` causes vanishing gradients (`0.25^4 ≈ 0.004`) in deep stacks.
