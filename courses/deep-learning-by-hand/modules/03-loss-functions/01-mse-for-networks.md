# MSE for Networks

A **loss function** turns a network's predictions and the true targets into a single non-negative number: lower means better, `0.0` means perfect.

For regression (and for our first simple backprop derivations), **Mean Squared Error (MSE)** is the standard choice:

```python
mse = sum((p - y) ** 2 for p, y in zip(preds, targets)) / len(preds)
```

## Derivative of MSE

With respect to each prediction `p_i`, the derivative of MSE is:

```python
dL_dp_i = (2.0 / len(preds)) * (p_i - y_i)
```

Because squared errors penalise large misses heavily (a miss of `2.0` costs `4x` more than a miss of `1.0`), MSE pushes the network hardest on its worst mistakes.
