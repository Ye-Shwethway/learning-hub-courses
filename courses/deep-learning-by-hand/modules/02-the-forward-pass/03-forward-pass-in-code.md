# Forward Pass in Code

Hard-coding `W1` and `W2` works for 2 layers, but real networks can have 3, 4, or more layers. We can represent a whole network cleanly as a list of layer dicts:

```python
layers = [
    {"W": W1, "b": b1, "activation": "relu"},
    {"W": W2, "b": b2, "activation": "sigmoid"},
]
```

## Caching Intermediate Values for Backprop

During training, backpropagation needs both the **pre-activation** `z` and the **activation** `a` from every layer. Storing `activations = [x, a1, a2, ...]` and `zs = [z1, z2, ...]` during the forward pass costs almost nothing and makes the backward pass clean and bug-free.
