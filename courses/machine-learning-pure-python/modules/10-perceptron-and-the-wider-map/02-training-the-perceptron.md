# Training a Perceptron: AND Works, XOR Fails

Training a perceptron runs `epochs` passes over all `(x, y)` pairs, applying `perceptron_step` to each row in order.

A famous theorem (the **Perceptron Convergence Theorem**) guarantees that if two classes can be separated by a single straight line (i.e. they are **linearly separable**), the perceptron will find a 100%-accurate boundary in finite steps.

If the classes are **not** linearly separable, no single straight line can separate them — no matter how many epochs you train.

<!-- page -->

## Worked Hand-Trace: AND (100%) vs XOR (Stalls at 50%)

Compare the two 4-row logic gates on `X = [[0, 0], [0, 1], [1, 0], [1, 1]]`:

- **Logical AND (`y = [0, 0, 0, 1]`):** Only `[1, 1]` is `1`. A single line `0.2*x0 + 0.1*x1 - 0.3 >= 0` separates `[1, 1]` cleanly from the other three points! After a few passes from `w=[0, 0], b=0`, accuracy reaches **`1.0` (4/4)**.
- **Logical XOR (`y = [0, 1, 1, 0]`):** `[0, 1]` and `[1, 0]` are `1` on opposite corners, while `[0, 0]` and `[1, 1]` are `0` on the other diagonal. Draw any straight line on the 2D plane: at least one corner is always on the wrong side! After 30 epochs, accuracy stalls at **`0.5`**.

```python
def fit_perceptron(X, y, lr=0.1, epochs=30):
    weights = [0.0] * len(X[0])
    bias = 0.0
    for _ in range(epochs):
        for x, yi in zip(X, y):
            z = sum(xi * wi for xi, wi in zip(x, weights)) + bias
            y_hat = 1 if z >= 0 else 0
            err = yi - y_hat
            if err != 0:
                weights = [w + lr * err * xi for w, xi in zip(weights, x)]
                bias += lr * err
    correct = sum(
        1 for x, yi in zip(X, y)
        if (1 if sum(xi * wi for xi, wi in zip(x, weights)) + bias >= 0 else 0) == yi
    )
    return (weights, bias, correct / len(y))

X = [[0, 0], [0, 1], [1, 0], [1, 1]]
_, _, acc_and = fit_perceptron(X, [0, 0, 0, 1])
_, _, acc_xor = fit_perceptron(X, [0, 1, 1, 0])
print(acc_and, acc_xor)  # 1.0 0.5
```

<!-- page -->

## Why XOR Changed AI History

**Watch out:**
- **Infinite loop without `epochs`:** On non-linearly-separable data like XOR, a `while mistakes > 0:` loop will never terminate. Always cap training with `epochs`.
- **Linear boundary limit:** Increasing `epochs` to 10,000 or changing `lr` cannot make a single perceptron solve XOR — the geometry itself requires a hidden layer (next lesson).

## Key Points
- A single perceptron achieves 100% accuracy on linearly separable problems like AND and OR.
- XOR is not linearly separable, proving why single-layer perceptrons cannot learn curved or multi-region boundaries.
- Always bound training with `epochs` so non-separable datasets terminate cleanly.
