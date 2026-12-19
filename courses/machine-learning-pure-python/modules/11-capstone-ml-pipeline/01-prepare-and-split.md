# Capstone Part 1: Clean, Encode, Split & Scale

In this 3-lesson capstone, you assemble a complete **pure-Python ML pipeline** on a fictional 16-row service-ticket triage dataset (`wait_mins`, `complexity`, `channel` in `{'web', 'phone'}`, target `escalated` in `{0, 1}`):

1. **Part 1:** Encode `'channel'` (`'phone' -> 1.0`, `'web' -> 0.0`), split 75/25 with `random.Random(42)`, impute any missing `None` numeric feature using **train means only**, and standardise using **train mean/std only** (zero data leakage!).
2. **Part 2:** Train both **Logistic Regression** and **k-NN** on the exact same prepared split.
3. **Part 3:** Score both models with confusion matrices, precision, recall, and F1, and report the winner.
