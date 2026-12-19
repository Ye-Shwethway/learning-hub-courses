# Gaussian Naive Bayes for Numeric Features

For continuous numeric features, **Gaussian Naive Bayes** fits a bell curve (mean $\mu_{c,j}$ and variance $\sigma_{c,j}^2$) per feature per class and adds **log-probabilities** (summing logs avoids floating-point underflow!):

$$\ln \mathcal{N}(x \mid \mu, \sigma^2) = -\frac{1}{2}\ln(2\pi\sigma^2) - \frac{(x - \mu)^2}{2\sigma^2}$$

The predicted class is the one with the highest $\ln P(c) + \sum_j \ln \mathcal{N}(x_j \mid \mu_{c,j}, \sigma_{c,j}^2)$.
