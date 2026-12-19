# Defining Functions & Docstrings

Functions bundle reusable logic under a clear name using `def`:

```python
def greet_user(username):
    """Display a simple greeting for the given username."""
    print(f"Hello, {username.title()}!")
```

- The triple-quoted string on the first line of the body is a **docstring**, documenting what the function does.
- **Parameter**: the variable listed in `def greet_user(username):`.
- **Argument**: the actual value passed when calling `greet_user("ada")`.
