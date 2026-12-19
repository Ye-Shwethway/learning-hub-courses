# One-Hot Targets and the Data

To classify into `K` classes (for example 3 invented botanical species: `0`, `1`, `2`), our output layer has `K` neurons — one per class — followed by **softmax**.

Each integer label `y` becomes a **one-hot vector** of length `K`:

- `0 -> [1.0, 0.0, 0.0]`
- `1 -> [0.0, 1.0, 0.0]`
- `2 -> [0.0, 0.0, 1.0]`

Why not just use raw numbers `0, 1, 2` on one output neuron? Because that would imply class `2` is "twice" class `1` and "further" from class `0` than class `1` is. One-hot encoding treats every class equally.
