# Early Stopping

One of the simplest and most effective regularisers is **early stopping**:

1. After every epoch, check the validation loss.
2. Whenever `val_loss < best_loss - min_delta`, save a copy of the weights as your best checkpoint and reset `wait = 0`.
3. Otherwise, increment `wait += 1`.
4. As soon as `wait >= patience`, stop training and **restore the best checkpoint** — not the weights from the final, overfitted epoch!
