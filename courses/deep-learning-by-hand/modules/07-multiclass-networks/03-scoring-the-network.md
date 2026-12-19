# Scoring the Network

Overall accuracy tells you the fraction of examples predicted right, but in multiclass tasks it can hide **which** classes the model confuses.

A **confusion matrix** `M` is a `K x K` grid where:
- Row `r` is the **true class**.
- Column `c` is the **predicted class**.
- Every entry on the **diagonal** (`M[c][c]`) is a correct prediction; every off-diagonal entry tells you the exact mistake pattern.
