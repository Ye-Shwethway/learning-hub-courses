# Weight Initialisation

What happens if you initialise every weight in a hidden layer to `0.0`?

Every hidden neuron receives the exact same inputs, produces the exact same output, receives the exact same gradient, and stays an **identical clone** of every other neuron in that layer forever! That trap is called **symmetry**.

## Breaking Symmetry With Glorot (Xavier) Initialisation

To break symmetry without making pre-activations explode or saturate, **Glorot uniform initialisation** draws weights uniformly from `[-limit, +limit]`, where:

```python
limit = math.sqrt(6.0 / (fan_in + fan_out))
```

Using a seeded `random.Random(seed)` keeps every experiment 100% reproducible while letting each hidden neuron specialise in a different feature.
