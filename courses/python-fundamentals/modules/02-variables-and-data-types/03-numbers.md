# Integers, Floats & Constants

Python supports whole numbers (`int`) and decimal numbers (`float`).

## Arithmetic Operators

- `+`, `-`, `*`, `/` (standard division always returns a `float`, even `4 / 2 == 2.0`).
- `//` performs floor (integer) division; `%` returns the remainder; `**` raises to a power (`2 ** 3 == 8`).
- Underscores make large numbers readable without changing their value: `population = 14_000_000`.

## Multiple Assignment & Constants

```python
x, y, z = 1, 2, 3
MAX_CONNECTIONS = 5000  # ALL_CAPS signals a constant by convention
```

When displaying floats, format explicitly (`f"{price:.2f}"` or `round(val, 2)`) to avoid binary floating-point surprises like `0.30000000000000004`.
