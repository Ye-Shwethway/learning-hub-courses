# Variables & Naming Rules

A **variable** is a label attached to a value using `=`. You can reassign the label to a new value at any time:

```python
message = 'First message'
print(message)
message = 'Updated message'
print(message)
```

### Trace

1. Line 1 binds `message` to `'First message'`.
2. Line 2 prints `First message`.
3. Line 3 rebinds `message` to `'Updated message'`.
4. Line 4 prints `Updated message`.

<!-- page -->

## Variable Naming Rules

Python variable names:
- May contain letters, digits, and underscores (`_`) — use `snake_case` like `total_items_2`.
- **Cannot** start with a digit (`1st_place` is invalid).
- **Cannot** contain hyphens (`user-name` is subtraction, not a name) or spaces.
- **Cannot** be a reserved Python keyword (`for`, `if`, `def`, `return`).

> **Watch out:** Using `=` assigns a value (`x = 5`); testing whether two values are equal uses `==` (covered in Module 05). Mixing them up is one of the most common beginner mistakes.

<!-- page -->

## Key Points

- Bind values with `name = value` and rebind them anytime.
- Use `snake_case` names with letters, digits, and underscores — never start with a digit or use hyphens/keywords.
