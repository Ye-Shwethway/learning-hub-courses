# One Neuron, Three Activations

Replace the perceptron's hard step with a smooth **activation function**, and you get a modern artificial neuron:

1. Compute the pre-activation score: `z = sum(w_i * x_i) + b`
2. Apply an activation function: `a = f(z)`

## The Three Classic Activations

| Name | Formula | Output Range | Typical Role |
|---|---|---|---|
| **Sigmoid** | `1 / (1 + math.exp(-z))` | `(0, 1)` | Binary probabilities & classic MLPs |
| **Tanh** | `math.tanh(z)` | `(-1, 1)` | Zero-centred hidden activations |
| **ReLU** | `max(0.0, z)` | `[0, +inf)` | Fast, simple hidden layers |

## Why Non-Linearity Matters

If a neuron only computed `z = w * x + b` with no non-linear activation, stacking ten layers would still collapse into a single linear equation. The activation function bends the space so stacked layers can learn curves, corners, and complex boundaries.
