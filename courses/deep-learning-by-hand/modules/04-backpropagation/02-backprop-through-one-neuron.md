# Backprop Through One Neuron

When a neuron has multiple inputs `x = [x0, x1, ..., xn]` and weights `w = [w0, w1, ..., wn]`, backpropagation computes **three** things from an incoming upstream gradient `dL_da`:

1. Local pre-activation gradient: `dL_dz = dL_da * a * (1.0 - a)` (for sigmoid)
2. Parameter gradients (to update this neuron):
   - `dW[i] = dL_dz * x[i]`
   - `db = dL_dz`
3. Input gradient (to pass backward to the previous layer!):
   - `dx[i] = dL_dz * w[i]`

That third piece — `dx` — is the key to multi-layer backpropagation: every layer hands its input gradient backward so the earlier layer knows how to improve.
