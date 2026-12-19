# Min-Max Scaling (0 to 1) by Hand

When one feature ranges from `0` to `10000` (income) and another from `1` to `5` (rooms), distance-based models and gradient descent are dominated by the larger scale.

**Min-max scaling** maps every value $x$ into $[0, 1]$:

$$x_{\text{scaled}} = \frac{x - x_{\min}}{x_{\max} - x_{\min}}$$

If $x_{\max} == x_{\min}$ (a constant feature), return `0.0` to avoid division by zero.
