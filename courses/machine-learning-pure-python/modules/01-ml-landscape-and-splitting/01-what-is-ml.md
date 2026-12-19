# What Is Machine Learning?

In traditional programming, you write explicit rules (`if temperature > 38: ...`). In **machine learning**, you give a program examples and let an algorithm tune parameters from the data itself.

## Core Categories

- **Supervised learning**: every training example carries a target label `y`.
  - **Regression** predicts a continuous number (e.g. daily shop revenue).
  - **Classification** predicts a discrete class (e.g. urgent vs routine).
- **Unsupervised learning**: examples have **no** labels; the algorithm discovers structure (e.g. grouping similar items with k-means).
- **Batch learning**: trains on all available examples at once — the approach we build throughout this pack.

In professional work you often call libraries like `scikit-learn` (`model.fit(X, y)`). In this pack you will implement what `fit` and `predict` actually do in plain Python so nothing stays a black box.
