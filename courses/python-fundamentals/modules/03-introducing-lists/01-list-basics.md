# List Basics & Indexing

A **list** stores an ordered sequence of items inside square brackets `[...]`. Python counts indices from **`0`**, and negative indices count backward from the end (`-1` is the last item):

```python
colors = ['red', 'green', 'blue']
print(colors[0])
print(colors[-1])
print(colors[1].title())
```

### Trace

1. `colors[0]` fetches the first element -> prints `red`.
2. `colors[-1]` fetches the last element -> prints `blue`.
3. `colors[1]` is `'green'`; `.title()` capitalises it -> prints `Green`.

> **Watch out:** Accessing `items[0]` or `items[-1]` on an **empty** list `[]` raises an `IndexError`!

<!-- page -->

## Guarding Empty Lists With `if` (Module 05 Preview)

Before indexing a list that might be empty, check whether it has any elements using an `if` statement (we will study `if` in full in Module 05). In Python, an empty list `[]` counts as false (`not items` is true):

```python
def first_and_last(items):
    if not items:
        return None
    return (items[0], items[-1])
```

### Trace

1. `first_and_last([])`: `items` is empty, so `not items` is true -> enters the indented block and returns `None` without crashing.
2. `first_and_last(['a', 'b', 'c'])`: `not items` is false -> skips `return None` and returns `('a', 'c')`.

<!-- page -->

## Key Points

- Lists use `[...]` with zero-based indexing (`items[0]`) and negative indexing from the end (`items[-1]`).
- Always guard with `if not items: return None` before indexing a list that could be empty.
