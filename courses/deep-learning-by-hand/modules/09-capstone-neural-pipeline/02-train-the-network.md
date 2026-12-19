# Capstone Part 2: Train the Network

Now wire together everything you built in Modules 1–8 into one clean training function for a `2 -> 4 (sigmoid) -> 3 (softmax)` classifier:

- Forward pass with sigmoid hidden layer and stable softmax output.
- Categorical cross-entropy loss on both `train` and `val` splits every epoch.
- Backpropagation with optional **L2 weight decay** (`grad_w + weight_decay * w`, leaving biases unregularised).

Logging both `train_losses` and `val_losses` at every epoch gives you full visibility into convergence and generalisation.
