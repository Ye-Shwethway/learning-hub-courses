# Backprop Through a Hidden Layer

Now we put the whole chain together for a 2-layer sigmoid network (`input -> hidden -> output`) with loss `L = 0.5 * (out - y)^2`:

1. **Forward pass**: compute hidden activations `h` and scalar output `out`.
2. **Output layer gradient**:
   ```python
   delta_out = (out - y) * out * (1.0 - out)
   dW2 = [[delta_out * hj for hj in h]]
   db2 = [delta_out]
   ```
3. **Pass the error back to each hidden neuron `j`**:
   ```python
   delta_h[j] = (delta_out * W2[0][j]) * h[j] * (1.0 - h[j])
   ```
4. **Hidden layer parameter gradients**:
   ```python
   dW1[j][i] = delta_h[j] * x[i]
   db1[j] = delta_h[j]
   ```

## The Gold Standard: Numerical Gradient Checking

Before trusting any backpropagation implementation, verify every single entry of `dW1`, `db1`, `dW2`, `db2` against central finite differences `(L(p + eps) - L(p - eps)) / (2 * eps)`. When the max error is below `1e-6`, you know your backprop math is exact!
