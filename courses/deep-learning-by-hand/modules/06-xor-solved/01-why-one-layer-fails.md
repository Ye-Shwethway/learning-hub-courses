# Why One Layer Fails

In 1969, Minsky and Papert highlighted a famous roadblock for single-layer networks: the **XOR** (exclusive-OR) truth table.

| `x0` | `x1` | `XOR` |
|---|---|---|
| `0` | `0` | `0` |
| `0` | `1` | `1` |
| `1` | `0` | `1` |
| `1` | `1` | `0` |

Plot those four points on a 2D square: the two `1` corners sit on opposite diagonals, and the two `0` corners sit on the other diagonal. **No single straight line** can put both `1` corners on one side and both `0` corners on the other.

Because a single neuron always draws one straight decision boundary (`w0*x0 + w1*x1 + b = 0`), no amount of training epochs can push a single neuron past 75% accuracy on XOR.
