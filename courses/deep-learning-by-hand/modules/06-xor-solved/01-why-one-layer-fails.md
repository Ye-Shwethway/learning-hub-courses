# Why One Layer Fails

We now put our neural network machinery to the classic test: **logical XOR**.

| `x_0` | `x_1` | Target `y` |
| --- | --- | --- |
| `0` | `0` | `0` |
| `0` | `1` | `1` |
| `1` | `0` | `1` |
| `1` | `1` | `0` |

Plot those four points on the 2D plane: the `1`s sit at `(0, 1)` and `(1, 0)`, while the `0`s sit on the opposite diagonal `(0, 0)` and `(1, 1)`. A single neuron (whether step or sigmoid) computes one linear score `w_0*x_0 + w_1*x_1 + b` (`(1×2)·(2×1) → (1×1)`), which can only draw **one straight line**. No straight line can separate opposite corners of a square!

<!-- page -->

## Worked Verification: Grid Search Proves AND Is Separable, XOR Is Not

Check every integer line `w0, w1 in [-2..2]`, `b in [-3..3]` (`5 × 5 × 7 = 175` lines):
- On **AND** (`[0, 0, 0, 1]`): `(w0=1, w1=1, b=-2)` achieves `4/4` (`is_linearly_separable -> True`).
- On **XOR** (`[0, 1, 1, 0]`): **0 out of 175** lines achieve `4/4` (`is_linearly_separable -> False`).
- Training a single sigmoid neuron on XOR for 500 epochs stalls with predictions near `[0.5, 0.5, 0.5, 0.5]` and accuracy `<= 0.75`.

```python
def is_linearly_separable(xs, ys):
    for w0 in range(-2, 3):
        for w1 in range(-2, 3):
            for b in range(-3, 4):
                if all(((w0 * x[0] + w1 * x[1] + b) >= 0) == (y == 1) for x, y in zip(xs, ys)):
                    return True
    return False

xs = [[0, 0], [0, 1], [1, 0], [1, 1]]
print("AND:", is_linearly_separable(xs, [0, 0, 0, 1]))  # True
print("XOR:", is_linearly_separable(xs, [0, 1, 1, 0]))  # False
```

<!-- page -->

## Why More Epochs Cannot Save One Layer

**Watch out:**
- **Geometry vs optimization:** When a single sigmoid neuron gets 50%–75% accuracy on XOR, increasing `epochs` to 100,000 or tweaking `lr` will never reach 100%. The problem is not the optimizer — a single linear boundary simply cannot express XOR. You need a hidden layer (next lesson).

## Key Points
- A single neuron draws one straight boundary `w · x + b = 0` (`(1×2)·(2×1)`).
- XOR places its two classes on opposite diagonals, making it **not linearly separable**.
- Solving XOR requires at least one non-linear hidden layer.
