# Forward Pass by Hand

Stacking two layers turns a single neuron into a **Multi-Layer Perceptron (MLP)**. Consider the classic **2-2-1** network:

- **Input**: 2 numbers `x = [x0, x1]`
- **Hidden layer**: 2 neurons with weights `W1` (2x2), biases `b1` (length 2), activation `sigmoid` -> produces `h = [h0, h1]`
- **Output layer**: 1 neuron with weights `W2` (1x2), bias `b2` (length 1), activation `sigmoid` -> produces `y_hat`

The hidden layer transforms the raw inputs into two new learned features `h0` and `h1`. The output neuron then makes its decision using `h` instead of raw `x`.

```python
h = dense_layer(x, W1, b1, 'sigmoid')
y_hat = dense_layer(h, W2, b2, 'sigmoid')[0]
```

Tracing a tiny 2-2-1 network by hand gives you complete intuition for every multi-layer network that follows.
