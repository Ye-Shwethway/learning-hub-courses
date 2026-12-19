# Standardisation (z-Scores) by Hand

Min-max scaling is sensitive to a single extreme outlier. **Standardisation** centers a feature at mean $\mu = 0$ and population standard deviation $\sigma = 1$:

$$z = \frac{x - \mu}{\sigma}, \quad \mu = \frac{1}{n}\sum x_i, \quad \sigma = \sqrt{\frac{1}{n}\sum (x_i - \mu)^2}$$

In `scikit-learn`, this is `StandardScaler`. Here you compute $\mu$ and $\sigma$ directly with `math.sqrt`.
