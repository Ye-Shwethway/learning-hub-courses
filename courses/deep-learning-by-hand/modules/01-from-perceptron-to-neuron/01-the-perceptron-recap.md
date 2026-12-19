# The Perceptron Recap

A neural network starts with a surprisingly simple building block: a **perceptron**. Invented in 1957, a perceptron takes a list of numbers `x`, multiplies each input by a **weight** `w`, adds a **bias** `b`, and passes that total through a hard threshold (a step function).

```python
z = sum(wi * xi for wi, xi in zip(weights, x)) + bias
output = 1 if z >= 0.0 else 0
```

## Worked Example: Logical AND

Suppose `weights = [1.0, 1.0]` and `bias = -1.5`:

| `x` | `z = x0 + x1 - 1.5` | Output (`z >= 0`) |
|---|---|---|
| `[0, 0]` | `-1.5` | `0` |
| `[0, 1]` | `-0.5` | `0` |
| `[1, 0]` | `-0.5` | `0` |
| `[1, 1]` | `+0.5` | `1` |

Because a single straight line (`x0 + x1 = 1.5`) separates the `1` point from the three `0` points, one perceptron solves AND cleanly.

## Why We Will Soon Upgrade It

The hard step function jumps instantly from `0` to `1` at `z = 0`. Everywhere else its slope is flat (`0`), which gives gradient-based learning no hint about which way to nudge the weights. In the next lesson we replace that hard step with smooth activation functions.
