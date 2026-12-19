# k-NN Classification & Regression

Once you have the $k$ nearest training indices:

- **Classification:** take the **majority vote** among their labels (breaking vote ties deterministically by choosing the smallest label!).
- **Regression:** take the **mean** of their target values.

Small $k$ (like `k=1`) follows noise closely (high variance); large $k$ smooths boundaries (higher bias).
