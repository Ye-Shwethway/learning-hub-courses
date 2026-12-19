# Polynomial Features, Overfitting & Ridge Penalty

Adding polynomial powers `[x, x**2, x**3, ...]` lets a linear model bend to fit curves. Push the degree too high on a tiny training set and the curve wiggles through every training point (**low train error**) while exploding on unseen points (**high test error**) — **overfitting**.

## Ridge Regularisation (L2 Penalty)

**Ridge regression** adds a penalty $\alpha \sum w_j^2$ to the cost (never penalizing the bias $b$):

$$J_{\text{ridge}} = \text{MSE} + \alpha \sum_{j} w_j^2, \quad \frac{\partial J_{\text{ridge}}}{\partial w_j} = \frac{\partial \text{MSE}}{\partial w_j} + 2 \alpha w_j$$

This shrinks overly large weights and keeps the fitted curve smooth.
