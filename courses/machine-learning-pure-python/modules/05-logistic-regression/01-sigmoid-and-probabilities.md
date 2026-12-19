# The Sigmoid Function & Probabilities

Linear regression outputs any real number from $-\infty$ to $+\infty$. To predict a **probability** between `0` and `1` for binary classification, pass the linear score $z = w \cdot x + b$ through the **sigmoid** function:

$$\sigma(z) = \frac{1}{1 + e^{-z}}$$

- When $z = 0$, $\sigma(0) = 0.5$ (the default decision boundary).
- Large positive $z$ approaches `1.0`; large negative $z$ approaches `0.0`.
