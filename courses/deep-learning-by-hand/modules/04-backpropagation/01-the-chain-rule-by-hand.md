# The Chain Rule by Hand

Backpropagation is not magic — it is the **chain rule** from calculus applied step by step from the loss back to each weight.

For a 1-input sigmoid neuron with loss `L = 0.5 * (a - y)^2`, `a = sigmoid(z)`, `z = w * x + b`:

1. `dL/da = a - y`
2. `da/dz = a * (1 - a)`
3. `dz/dw = x` and `dz/db = 1`

Multiply them along the chain:

```python
dL_dz = (a - y) * a * (1.0 - a)
dL_dw = dL_dz * x
dL_db = dL_dz
```

## Numerical Sanity Check (Finite Differences)

You never have to guess if your calculus is right. Nudge any parameter `v` by a tiny `eps = 1e-5` up and down:

```python
num_grad = (f(v + eps) - f(v - eps)) / (2.0 * eps)
```

If your analytic formula agrees with `num_grad` to 5+ decimal places, your gradient code is rock-solid!
