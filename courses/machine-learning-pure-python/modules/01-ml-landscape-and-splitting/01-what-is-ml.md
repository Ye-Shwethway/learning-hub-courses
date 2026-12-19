# What Is Machine Learning?

In traditional programming, you write explicit `if` rules by hand to turn inputs into answers. In **machine learning (ML)**, you give a computer examples of inputs and let an algorithm learn the numerical rule that maps inputs to outputs.

There are two core families you will build from scratch in this course:

- **Supervised learning**: every training example comes with a known answer (a label).
  - **Regression** predicts a continuous number (like a house price, temperature, or electricity bill).
  - **Classification** predicts a discrete category (like spam vs not spam, or escalated vs normal).
- **Unsupervised learning**: there are no labels at all. The algorithm discovers structure on its own, such as grouping similar records into clusters.

<!-- page -->

## Learning a Simple Linear Rule by Hand

A minimal regression model predicts an output `y_hat` from a single input `x` using a straight line:

```text
y_hat = slope * x + intercept
```

Suppose you measure 4 deliveries `(distance_km, cost_dollars)`:

| Example | `x` (km) | `y` ($) | Ratio `y / x` |
| --- | --- | --- | --- |
| 1 | 2 | 5 | `5 / 2 = 2.50` |
| 2 | 4 | 9 | `9 / 4 = 2.25` |
| 3 | 6 | 14 | `14 / 6 = 2.3333` |
| 4 | 8 | 18 | `18 / 8 = 2.25` |

Averaging the four ratios gives a quick slope estimate:

```text
average_slope = (2.50 + 2.25 + 2.3333 + 2.25) / 4 = 9.3333 / 4 = 2.3333
```

Using `slope = 2.3333` and `intercept = 0.0`, predicting for `x = 10` km gives `2.3333 * 10 + 0.0 = 23.3333`.

```python
def predict_linear(x, slope, intercept):
    return slope * x + intercept

def average_slope(xs, ys):
    ratios = [y / x for x, y in zip(xs, ys) if x != 0]
    return sum(ratios) / len(ratios) if ratios else 0.0

xs = [2, 4, 6, 8]
ys = [5, 9, 14, 18]
s = average_slope(xs, ys)
print(round(s, 4))                    # 2.3333
print(round(predict_linear(10, s, 0), 4))  # 23.3333
```

<!-- page -->

## Guarding Against Common Pitfalls

**Watch out:**
- **Zero inputs in `y / x`:** If any pair has `x == 0`, dividing `y / x` raises `ZeroDivisionError`. Filter out `x == 0` pairs before averaging, and return `0.0` if no valid pairs remain.
- **Confusing regression with classification:** Predicting a dollar amount or score is regression; predicting a class label (`0` or `1`, `'spam'` or `'ham'`) is classification. Even when class labels are stored as numbers `0` and `1`, the task is still classification.

## Key Points
- Supervised learning uses labeled examples: **regression** predicts continuous numbers, **classification** predicts discrete classes.
- Unsupervised learning finds patterns (such as clusters) in unlabeled data.
- A linear prediction rule `slope * x + intercept` turns learned numbers into predictions for new inputs.
- Always guard division steps against `x == 0` or empty lists.
