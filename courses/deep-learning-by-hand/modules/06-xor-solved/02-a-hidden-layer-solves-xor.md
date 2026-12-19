# A Hidden Layer Solves XOR

Add just **one hidden layer of 2 sigmoid neurons** (our 2-2-1 MLP), and backpropagation solves XOR cleanly!

Why? Think of XOR as:

```text
XOR(x0, x1) = OR(x0, x1) AND NOT(AND(x0, x1))
```

One hidden neuron can learn an OR-like boundary, the other can learn an AND-like (or NAND-like) boundary, and the output neuron combines those two hidden signals into the exact XOR answer — **automatically**, with zero hand-crafted rules, using only the backprop loop you already built!
