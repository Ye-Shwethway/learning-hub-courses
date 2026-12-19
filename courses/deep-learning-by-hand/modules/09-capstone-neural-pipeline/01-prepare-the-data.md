# Capstone Part 1: Prepare the Data

In this three-lesson capstone you will assemble an end-to-end pure-Python neural pipeline on a small invented 3-class sensor dataset — from raw features to trained model to full evaluation report.

Step 1 is **leak-free data preparation**:

1. Shuffle row indices deterministically with `random.Random(seed)`.
2. Split into `(X_train, y_train)` and `(X_val, y_val)`.
3. Compute each feature's `mean` and `std` **strictly on `X_train`**.
4. Standardise both `X_train` and `X_val` using those training-only statistics: `(x - mean) / std`.

Never peek at validation rows when computing scaling parameters!
