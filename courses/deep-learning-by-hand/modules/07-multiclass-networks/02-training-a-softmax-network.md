# Training a Softmax Network

Here is one of the nicest simplifications in all of deep learning. When a linear output layer produces `logits`, passes them through `probs = softmax(logits)`, and computes categorical cross-entropy against one-hot target `y_oh`:

```python
dL_dlogits = [p - y for p, y in zip(probs, y_oh)]
```

That's it! Just **predicted probability minus true target** for each class!

From `dL_dlogits`, backpropagation works identically to our 2-layer MLP — except now each hidden neuron `j` sums the error coming back from **all `K` output neurons**:

```python
upstream_h_j = sum(dL_dlogits[k] * W2[k][j] for k in range(K))
delta_h_j = upstream_h_j * h[j] * (1.0 - h[j])
```
