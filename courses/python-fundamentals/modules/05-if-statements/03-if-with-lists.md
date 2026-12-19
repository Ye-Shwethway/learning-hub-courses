# Using `if` Statements With Lists

## Empty-List Truthiness

In Python, an empty list `[]` is **falsy**, and any non-empty list is **truthy**:

```python
items = []
if items:
    print('Has items')
else:
    print('Empty list')
```

### Trace

1. `items` is `[]` (falsy), so the `if` branch is skipped.
2. The `else` branch runs and prints `Empty list`.

<!-- page -->

## Filtering One List Against Another

Combine a `for` loop with `if ... not in ...` to filter items while preserving original casing:

```python
current = ['Admin', 'Su']
new_users = ['su', 'Ken']
taken = [u.lower() for u in current]
available = []
for u in new_users:
    if u.lower() not in taken:
        available.append(u)
print(available)
```

### Trace

1. `taken` becomes `['admin', 'su']`.
2. `u = 'su'`: `'su' not in taken` is `False` -> skipped.
3. `u = 'Ken'`: `'ken' not in taken` is `True` -> appended as `'Ken'`.
4. Prints `['Ken']`.

> **Watch out:** Never remove elements from a list while iterating over that same list with `for x in items:` — skipping indices causes elements to be missed silently. Build a new result list instead!

<!-- page -->

## Key Points

- An empty list `[]` is falsy; `if items:` runs only when `items` has at least one element.
- Combine `for` + `if` to filter or format elements into a fresh list.
