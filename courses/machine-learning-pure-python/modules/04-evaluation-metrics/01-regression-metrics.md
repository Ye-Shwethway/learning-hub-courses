# MAE, MSE, RMSE & $R^2$ by Hand

Four standard regression metrics tell you different things about prediction errors $e_i = \hat{y}_i - y_i$:

- **MAE** $= \frac{1}{n} \sum |e_i|$ (average absolute error in original units)
- **MSE** $= \frac{1}{n} \sum e_i^2$ (penalizes large mistakes heavily)
- **RMSE** $= \sqrt{\text{MSE}}$ (back in original units)
- **$R^2$** $= 1 - \frac{\sum (y_i - \hat{y}_i)^2}{\sum (y_i - \bar{y})^2}$ (`1.0` = perfect, `0.0` = no better than always predicting $\bar{y}$)
