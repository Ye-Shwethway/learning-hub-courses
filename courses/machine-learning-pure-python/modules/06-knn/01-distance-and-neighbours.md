# Euclidean Distance & Finding $k$ Nearest Rows

**k-Nearest Neighbours (k-NN)** has no training weights at all — it simply stores the training set and finds the $k$ closest rows to a query point $q$ using **Euclidean distance**:

$$d(a, b) = \sqrt{\sum_{j} (a_j - b_j)^2}$$

To keep tie-breaking deterministic, sort by `(distance, row_index)` so earlier rows win ties cleanly.
