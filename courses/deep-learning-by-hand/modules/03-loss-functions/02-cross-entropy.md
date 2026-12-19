# Cross-Entropy

For classification, probabilities live between `0` and `1`. **Cross-entropy** measures how surprised the model is by the true label:

- **Binary cross-entropy** (target `y` is `0` or `1`, predicted probability `p`):
  ```python
  loss = -(y * math.log(p) + (1.0 - y) * math.log(1.0 - p))
  ```
- **Categorical cross-entropy** (one-hot target list `y_vec`, predicted probability list `p_vec`):
  ```python
  loss = -sum(yi * math.log(pi) for yi, pi in zip(y_vec, p_vec))
  ```

## Safe Clamping

`math.log(0.0)` raises a `ValueError`. Always clamp probabilities into `[eps, 1.0 - eps]` (for example `eps = 1e-12`) before taking `math.log`.

When the model is confidently **wrong** (`y = 1` but `p = 0.01`), `-math.log(0.01) = 4.605` — a huge penalty that drives a strong correction!
