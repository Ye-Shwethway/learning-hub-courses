# Defining Functions, Parameters & Arguments

You have been writing basic `def` functions since Module 01's primer. Now let's master the full vocabulary and design of Python functions.

## Parameter vs Argument & Docstrings

- A **parameter** is the variable name in the `def` header (`title`).
- An **argument** is the actual value passed when you call the function (`'Python Crash Course'`).
- A **docstring** (`"""..."""` on the first line inside `def`) documents what the function does.

```python
def favorite_book(title):
    """Return a sentence naming a favorite book."""
    return f'One of my favorite books is {title}.'

print(favorite_book('Alice in Wonderland'))
```

### Trace

1. Calling `favorite_book('Alice in Wonderland')` passes the argument `'Alice in Wonderland'` into parameter `title`.
2. Returns and prints `One of my favorite books is Alice in Wonderland.`.

<!-- page -->

## Key Points

- `def` starts a function definition; the first string literal inside is its docstring.
- **Parameters** live in `def name(param):`; **arguments** are the concrete values supplied at call time.
