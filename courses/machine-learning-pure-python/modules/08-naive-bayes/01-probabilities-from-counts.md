# Priors, Conditionals & Laplace Smoothing

**Naive Bayes** classifies by applying Bayes' theorem with the "naive" assumption that features are conditionally independent given the class $c$:

$$P(c \mid x_1, \dots, x_d) \propto P(c) \prod_{j=1}^{d} P(x_j \mid c)$$

## Laplace Smoothing

If a word or category never appeared in class $c$ during training, $P(x_j \mid c) = 0$ would wipe out the entire product! **Laplace smoothing** adds `1` to every count (and `V` = number of possible values to the denominator):

$$P(x_j = v \mid c) = \frac{\text{count}(x_j = v, c) + 1}{\text{count}(c) + V}$$
