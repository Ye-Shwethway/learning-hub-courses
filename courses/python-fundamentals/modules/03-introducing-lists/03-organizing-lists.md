# Organizing Lists & Length

Python provides both **in-place** and **non-destructive** ways to order a list:

- `items.sort()` sorts the list permanently in place (`items.sort(reverse=True)` for descending).
- `sorted(items)` returns a **new** sorted list and leaves `items` untouched.
- `items.reverse()` reverses the list in place.
- `len(items)` returns the number of elements in a list.
