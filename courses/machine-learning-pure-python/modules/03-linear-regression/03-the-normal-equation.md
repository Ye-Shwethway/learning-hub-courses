# The Closed-Form Normal Equation (1D)

For linear regression, you do not *have* to iterate with gradient descent — there is an exact closed-form solution (**the normal equation**). For a single feature $x$:

$$w = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2}, \quad b = \bar{y} - w \bar{x}$$

On small datasets, the normal equation gives the exact optimum in one pass with no learning rate to tune. On very wide datasets (tens of thousands of features), inverting the matrix becomes slow and gradient descent wins.
