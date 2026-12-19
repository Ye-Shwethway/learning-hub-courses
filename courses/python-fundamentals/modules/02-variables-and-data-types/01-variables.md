# Variables & Naming Rules

A **variable** is a label attached to a value in memory. You create one with `=` and can reassign it to a new value at any time:

```python
message = "Welcome to Python"
print(message)

message = "Variables can be reassigned"
print(message)
```

## Naming Rules & Conventions

- Variable names may contain letters, digits, and underscores (`_`), but **cannot** start with a digit.
- Spaces are not allowed; use `snake_case` (`user_name`, `total_score`).
- Avoid Python keywords (`if`, `for`, `class`) and built-in names (`list`, `str`, `print`).
- Descriptive names make code self-documenting.
