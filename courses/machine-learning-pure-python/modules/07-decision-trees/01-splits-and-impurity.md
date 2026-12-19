# Gini Impurity & Scoring a Candidate Split

A decision tree splits data with simple yes/no questions (`feature_j <= threshold`) that make the child groups as **pure** (single-class) as possible.

**Gini impurity** of a group of labels with class proportions $p_c$:

$$G = 1 - \sum_{c} p_c^2$$

- Pure group (`[1, 1, 1]`): $G = 1 - 1^2 = 0.0$.
- 50/50 split (`[0, 1]`): $G = 1 - (0.5^2 + 0.5^2) = 0.5$.

The weighted Gini impurity of splitting into left ($n_L$) and right ($n_R$) subsets is:

$$G_{\text{split}} = \frac{n_L}{n} G_L + \frac{n_R}{n} G_R$$
