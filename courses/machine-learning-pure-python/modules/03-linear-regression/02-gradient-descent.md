# Batch Gradient Descent by Hand

**Gradient descent** nudges weights downhill along the negative gradient of MSE:

$$\frac{\partial \text{MSE}}{\partial w_j} = \frac{2}{n} \sum_{i=1}^{n} (\hat{y}_i - y_i) x_{i,j}, \quad \frac{\partial \text{MSE}}{\partial b} = \frac{2}{n} \sum_{i=1}^{n} (\hat{y}_i - y_i)$$

Each epoch updates:
- `w[j] -= lr * grad_w[j]`
- `b -= lr * grad_b`

- Too small a learning rate `lr` creeps slowly.
- Too large an `lr` overshoots and diverges!
