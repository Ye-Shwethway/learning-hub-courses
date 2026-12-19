# The Perceptron & Its Learning Rule

A **perceptron** is the simplest artificial neuron — a weighted sum passed through a hard step function:

$$\hat{y} = \begin{cases} 1 & \text{if } w \cdot x + b \ge 0 \\ 0 & \text{otherwise} \end{cases}$$

When it misclassifies a training example $(x, y)$, the **perceptron learning rule** nudges the weights only on errors ($e = y - \hat{y} \in \{-1, 0, +1\}$):

- `w[j] += lr * (y - y_hat) * x[j]`
- `b += lr * (y - y_hat)`

If the prediction is already right ($y - \hat{y} = 0$), the weights do not change at all.
