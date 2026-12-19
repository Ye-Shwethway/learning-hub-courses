# Multilayer Networks, SVMs & PCA (Concept Map)

Now that you have built the core building blocks by hand, here is how three major ML families extend what you already know:

## 1. Multilayer Perceptrons (MLPs) & Hidden Layers
Stacking a **hidden layer** of neurons with a non-linear **activation function** (such as ReLU `max(0, z)` or sigmoid) lets neural networks combine simple lines into curved boundaries — solving XOR effortlessly. They train via **backpropagation** (applying the chain rule to compute gradients layer by layer).

## 2. Support Vector Machines (SVMs)
Instead of finding *any* separating line, a linear **SVM** finds the boundary with the **widest possible margin** (street) between the closest points of each class (the **support vectors**). With the **kernel trick**, SVMs can also separate non-linear data cleanly.

## 3. Dimensionality Reduction & PCA
When a dataset has hundreds of correlated features, **Principal Component Analysis (PCA)** projects the data onto a smaller set of perpendicular axes (principal components) that capture the **maximum variance** — speeding up training and aiding visualisation.
