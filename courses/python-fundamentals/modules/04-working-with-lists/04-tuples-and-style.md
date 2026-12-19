# Tuples & PEP 8 Style

A **tuple** is an immutable sequence written with parentheses:

```python
dimensions = (200, 50)
single_item = (42,)  # trailing comma makes it a 1-tuple
```

You cannot reassign an individual element of a tuple (`dimensions[0] = 250` raises `TypeError`), though you can rebind the variable to a brand-new tuple.

## PEP 8 Essentials

- Indent with **4 spaces** (never tabs mixed with spaces).
- Keep lines readable (around 79–88 characters).
- Use blank lines sparingly to group logical sections.
