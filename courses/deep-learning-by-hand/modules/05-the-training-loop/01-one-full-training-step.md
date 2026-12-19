# One Full Training Step

Every neural network training loop repeats four simple actions on a batch of examples `(xs, ys)`:

1. **Forward pass** on each example to get predictions.
2. **Accumulate gradients** across the batch and divide by `len(xs)` (average gradient).
3. **Update parameters**: subtract `lr * avg_grad` from every weight and bias.
4. **Measure loss** to verify the network actually improved.

Averaging gradients over a batch (instead of summing them) keeps the step size independent of how many rows are in the batch!
