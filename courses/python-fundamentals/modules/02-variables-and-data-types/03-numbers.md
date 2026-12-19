# Numbers, Floats & Constants

Python distinguishes whole numbers (`int`) from decimals (`float`). Key operators:
- `+`, `-`, `*`, `/` (true division — **always** returns a `float`, even `4 / 2 == 2.0`).
- `**` raises to a power (`3 ** 3 == 27`).
- `//` (floor division) gives the whole quotient (`135 // 60 == 2`).
- `%` (modulo) gives the remainder (`135 % 60 == 15`).

```python
total_minutes = 135
hours = total_minutes // 60
minutes = total_minutes % 60
print(hours, minutes)
print(round(19.99 * 1.07, 2))
```

### Trace

1. `135 // 60` evaluates to `2` whole hours; `135 % 60` evaluates to `15` leftover minutes -> prints `2 15`.
2. `19.99 * 1.07` is `21.3893`; `round(..., 2)` rounds it to `21.39` -> prints `21.39`.

> **Watch out:** Binary floating-point math can produce surprises like `0.1 + 0.2 == 0.30000000000000004`. Always use `round(value, 2)` (or formatting) for money and display decimals. Also remember `/` always returns a `float`; use `//` when you want an integer quotient.

<!-- page -->

## Key Points

- `/` always returns a `float`; use `//` for integer quotient, `%` for remainder, and `**` for exponents.
- Use `round(x, digits)` to round float results cleanly.
- Write constants in `ALL_CAPS` by convention (Python does not enforce a `const` keyword).
