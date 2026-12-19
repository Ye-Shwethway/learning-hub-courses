# The Chain Rule by Hand

**Backpropagation** is simply the **chain rule** of calculus applied systematically from loss back to weights. If a scalar loss `L` depends on `a`, `a` depends on `z`, and `z` depends on `w`, then:

```text
dL/dw = (dL/da) * (da/dz) * (dz/dw)
```

Whenever you write an analytic gradient by hand, you can verify it to ~10 decimal places with **central finite differences**:

```text
numerical_grad(fn, v, eps=1e-5) = (fn(v + eps) - fn(v - eps)) / (2 * eps)
```

<!-- page -->

## Worked Hand-Trace: 3-Link Scalar Chain + Numerical Check

Trace `z = w*x + b` → `a = sigmoid(z)` → `L = 0.5*(a - y)^2` at `x = 2.0, y = 1.0, w = 0.5, b = -0.5`:

1. **Forward links:**
   - Link 1: `z = (0.5)(2.0) + (-0.5) = 0.5000`
   - Link 2: `a = sigmoid(0.5) = 0.622459`
   - Link 3: `L = 0.5 * (0.622459 - 1.0)^2 = 0.071269`
2. **Local derivatives at each link:**
   - `dL/da = a - y = 0.622459 - 1.0 = -0.377541`
   - `da/dz = a * (1 - a) = 0.622459 * 0.377541 = 0.235004`
   - `dz/dw = x = 2.0`, `dz/db = 1.0`
3. **Multiply along the chain:**
   - `dL/dz = dL/da * da/dz = (-0.377541) * (0.235004) = -0.088723`
   - `dL/dw = dL/dz * x = (-0.088723) * 2.0 = -0.177447`
   - `dL/db = dL/dz * 1.0 = -0.088723`
4. **Finite-difference check (`eps = 1e-5`):** `(L(w+eps) - L(w-eps)) / (2*eps) = -0.177447` — difference `< 1e-11`!

```python
import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z)) if z >= 0 else math.exp(z) / (1.0 + math.exp(z))

def scalar_neuron_grads(x, y, w, b):
    z = w * x + b
    a = sigmoid(z)
    loss = 0.5 * (a - y) ** 2
    dL_dz = (a - y) * a * (1.0 - a)
    return loss, dL_dz * x, dL_dz

def numerical_grad(fn, v, eps=1e-5):
    return (fn(v + eps) - fn(v - eps)) / (2.0 * eps)

loss, dw, db = scalar_neuron_grads(2.0, 1.0, 0.5, -0.5)
num_dw = numerical_grad(lambda w: 0.5 * (sigmoid(w * 2.0 - 0.5) - 1.0) ** 2, 0.5)
print(round(dw, 6), round(num_dw, 6), f"{abs(dw - num_dw):.2e}")
```

<!-- page -->

## Avoiding One-Sided Finite-Difference Error

**Watch out:**
- **Forward vs central differences:** Using `(fn(v + eps) - fn(v)) / eps` only achieves `~1e-5` accuracy, whereas the **central** formula `(fn(v + eps) - fn(v - eps)) / (2 * eps)` cancels second-order error and matches analytic gradients to `~1e-10` or better!
- **Forgetting `a * (1 - a)`:** Dropping the activation derivative `da/dz` is the most common backprop bug; finite differences catch it immediately.

## Key Points
- Backpropagation multiplies local derivatives backward along the computational chain.
- `dL/dz` is reused to compute both `dL/dw = dL/dz * x` and `dL/db = dL/dz`.
- Central finite differences `(fn(v+eps) - fn(v-eps)) / (2*eps)` verify any analytic gradient to `~1e-10`.
