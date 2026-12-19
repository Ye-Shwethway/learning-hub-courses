# Log Loss & Training Logistic Regression

Instead of MSE, logistic regression minimizes **binary cross-entropy (log loss)**:

$$L = -\frac{1}{n} \sum_{i=1}^{n} \big[ y_i \ln(p_i) + (1 - y_i) \ln(1 - p_i) \big]$$

Remarkably, its gradient has the exact same clean form as linear regression:

$$\frac{\partial L}{\partial w_j} = \frac{1}{n} \sum_{i=1}^{n} (p_i - y_i) x_{i,j}, \quad \frac{\partial L}{\partial b} = \frac{1}{n} \sum_{i=1}^{n} (p_i - y_i)$$
