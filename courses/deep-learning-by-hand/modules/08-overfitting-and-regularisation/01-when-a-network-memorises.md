# When a Network Memorises

A neural network with many weights has enough capacity to memorise every quirk and noise wiggle in a small training set. When that happens:

- **Training loss** keeps falling toward `0`.
- **Validation loss** (measured on unseen data) drops at first, hits a minimum, and then **starts climbing**!

The difference `val_loss - train_loss` is the **generalisation gap**. Watching both curves together is how you catch overfitting early.
