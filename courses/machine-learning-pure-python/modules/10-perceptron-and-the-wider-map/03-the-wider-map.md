# Multilayer Networks, SVMs & PCA (Concept Map)

Every algorithm you built from scratch in this course sits on a clean map of modern machine learning. Three milestone ideas extend what you already know:

1. **Multilayer Neural Networks (MLPs):** stack **at least one hidden layer** of neurons with a **non-linear activation function** (such as ReLU or sigmoid) between layers.
2. **Support Vector Machines (SVMs):** among all hyperplanes that separate two classes, a linear SVM chooses the one that **maximizes the margin** — the widest gap between the nearest points of each class (the **support vectors**).
3. **Principal Component Analysis (PCA):** an unsupervised dimensionality-reduction method that projects high-dimensional features onto orthogonal axes (principal components) that preserve the **most variance**.

<!-- page -->

## Worked Numeric Intuition: How Two Hidden Units Solve XOR

A single perceptron failed on XOR (`[0,0]->0, [0,1]->1, [1,0]->1, [1,1]->0`). Watch what happens when we add a 2-unit hidden layer:
- Hidden unit `h1 = OR(x0, x1)`: outputs `1` if at least one input is `1`.
- Hidden unit `h2 = NAND(x0, x1)`: outputs `1` unless both inputs are `1`.
- Output unit `out = AND(h1, h2)`: outputs `1` only when both `h1 == 1` and `h2 == 1`!

| `(x0, x1)` | `h1 = OR` | `h2 = NAND` | `out = AND(h1, h2)` | True XOR |
| --- | --- | --- | --- | --- |
| `(0, 0)` | `0` | `1` | **`0`** | `0` |
| `(0, 1)` | `1` | `1` | **`1`** | `1` |
| `(1, 0)` | `1` | `1` | **`1`** | `1` |
| `(1, 1)` | `1` | `0` | **`0`** | `0` |

In the `(h1, h2)` hidden space, XOR becomes linearly separable — **4/4 exact!**

```python
def step(z):
    return 1 if z >= 0 else 0

def xor_mlp(x0, x1):
    h1 = step(x0 + x1 - 0.5)        # OR
    h2 = step(-x0 - x1 + 1.5)       # NAND
    return step(h1 + h2 - 1.5)      # AND(h1, h2)

print([xor_mlp(a, b) for a, b in [(0, 0), (0, 1), (1, 0), (1, 1)]])
# [0, 1, 1, 0]
```

<!-- page -->

## Key Distinctions Across the Map

**Watch out:**
- **Linear layers without non-linear activations:** Stacking two linear transformations `W2 * (W1 * x)` algebraically collapses into a single linear matrix `(W2 * W1) * x` — still unable to solve XOR! You need **both** a hidden layer **and** a non-linear activation.
- **Unscaled features before PCA or SVM:** Just like k-NN, both PCA (variance) and SVMs (margin distance) are distorted if one feature has a 1000x larger numeric range than another.

## Key Points
- **MLPs** solve non-linear problems like XOR using hidden layers + non-linear activations (ReLU, sigmoid).
- **Linear SVMs** pick the separating hyperplane with the maximum margin to the nearest support vectors.
- **PCA** reduces dimensionality by projecting data onto orthogonal directions of maximum variance.
