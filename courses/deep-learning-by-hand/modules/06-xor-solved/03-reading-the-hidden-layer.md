# Reading the Hidden Layer

How did the 2-2-1 network actually solve XOR? Look at the **hidden-layer coordinates** `[h0, h1]` produced for each of the four inputs!

In raw `(x0, x1)` space, `(0, 0)` and `(1, 1)` sit on opposite corners. After the hidden layer transforms them into `(h0, h1)` space, the network **folds the plane** so `(0, 0)` and `(1, 1)` land on one side of a single line, while `(0, 1)` and `(1, 0)` land on the other side.

That is the core secret of deep learning: **hidden layers learn new coordinate systems where hard problems become linearly separable**.
