# A Neuron That Learns

With a smooth sigmoid activation `a = sigmoid(z)`, we can measure error on a single example `(x, y)` using squared error:

```python
loss = 0.5 * (a - y) ** 2
```

By the chain rule, how fast does `loss` change when we nudge `z`?

```python
delta = (a - y) * a * (1.0 - a)
```

That single number `delta` tells us the gradient for every weight and the bias:

```python
grad_w_i = delta * x_i
grad_b   = delta
```

To lower the loss, we step **downhill** by a small learning rate `lr`:

```python
w_i -= lr * delta * x_i
b   -= lr * delta
```

Repeat that simple update across the dataset for many epochs, and one smooth neuron learns the logical AND gate all by itself!
