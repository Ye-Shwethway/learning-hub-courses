# Tuples & PEP 8 Style

A **tuple** is an **immutable** ordered sequence written with parentheses `(10, 20)`. Unlike lists, once a tuple is created you cannot change its elements (`coords[0] = 99` raises a `TypeError`) — you instead build a new tuple:

```python
dims = (10, 20)
width, height = dims
scaled = (width * 2, height * 2)
print(scaled)
```

### Trace

1. `width, height = dims` unpacks `width = 10` and `height = 20`.
2. `(width * 2, height * 2)` builds a brand-new tuple `(20, 40)` -> prints `(20, 40)`.

<!-- page -->

## Single-Element Tuples & PEP 8

It is the **comma**, not the parentheses, that makes a tuple! `(5)` is just the integer `5`; a 1-element tuple requires a trailing comma: `(5,)`.

Follow **PEP 8** style conventions: 4-space indentation, spaces around operators (`a + b`), and clean `snake_case` names.

> **Watch out:** Trying to assign `coords[0] = 99` raises `TypeError: 'tuple' object does not support item assignment`. If you need different values, create a new tuple or rebind the variable.

<!-- page -->

## Key Points

- Tuples `(a, b)` are immutable sequences; modifying an element raises `TypeError`.
- A one-element tuple needs a trailing comma: `(5,)`.
- Follow PEP 8: 4-space indentation and readable `snake_case` names.
