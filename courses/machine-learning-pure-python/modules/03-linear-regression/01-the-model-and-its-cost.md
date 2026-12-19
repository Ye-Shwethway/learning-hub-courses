# Linear Model Prediction & MSE Cost Function

A linear regression model predicts a continuous target as a weighted sum of features plus a bias $b$:

$$\hat{y} = w_0 x_0 + w_1 x_1 + \dots + w_{d-1} x_{d-1} + b$$

To measure how wrong a set of weights is across $n$ examples, we compute the **Mean Squared Error (MSE)**:

$$\text{MSE} = \frac{1}{n} \sum_{i=1}^{n} (\hat{y}_i - y_i)^2$$

Training linear regression simply means finding the weights $w$ and bias $b$ that minimize MSE.
