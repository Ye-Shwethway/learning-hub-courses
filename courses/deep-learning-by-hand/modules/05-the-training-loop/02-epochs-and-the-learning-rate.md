# Epochs and the Learning Rate

One pass over the entire training set is called an **epoch**. Recording the loss after each epoch produces a **loss curve** — your #1 diagnostic tool:

- **Too small a learning rate**: the loss crawls downward painfully slowly.
- **Just right**: the loss drops smoothly and settles near a low value.
- **Too large a learning rate**: the weights overshoot the valley, causing the loss to bounce around or climb.

Always inspect the first and last values of `loss_history` to confirm training actually converged.
