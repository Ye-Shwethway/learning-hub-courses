# Layers as Lists of Neurons

A **dense (fully connected) layer** is simply a list of neurons that all read the same input vector `x`.

If a layer has `n_out` neurons and receives an input vector of length `n_in`:
- `weights` is a list of `n_out` weight lists, each of length `n_in` (so `weights[j]` belongs to neuron `j`).
- `biases` is a list of `n_out` floats (`biases[j]` belongs to neuron `j`).
- The layer produces a list of `n_out` activations.

```python
outputs = []
for w_row, b in zip(weights, biases):
    z = sum(wi * xi for wi, xi in zip(w_row, x)) + b
    outputs.append(activate(z))
```

No special matrix library is needed — plain Python lists of lists make every index and shape visible!
