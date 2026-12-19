# List Comprehensions & Slicing

## List Comprehensions

A **list comprehension** compresses a `for` loop that builds a list into one clear expression `[expr for item in iterable]`:

```python
cubes = [x ** 3 for x in range(1, 5)]
print(cubes)
```

### Trace

1. `range(1, 5)` produces `1, 2, 3, 4`.
2. Each `x` is cubed (`1, 8, 27, 64`) and collected into a new list -> prints `[1, 8, 27, 64]`.

<!-- page -->

## Slicing (`items[start:stop]`) & Copying (`items[:]`)

A **slice** extracts a sub-list from `start` up to (not including) `stop`:
- `items[:3]` takes the first 3 elements (`0, 1, 2`).
- `items[:]` omits both ends, creating a **shallow copy** of the whole list.

```python
items = ['a', 'b', 'c', 'd']
first_three = items[:3]
cloned = items[:]
cloned.append('e')
print(first_three)
print(cloned)
print(items)
```

### Trace

1. `items[:3]` builds `['a', 'b', 'c']`.
2. `items[:]` copies all 4 items; appending `'e'` updates only `cloned`.
3. Prints `['a', 'b', 'c']`, `['a', 'b', 'c', 'd', 'e']`, and original `['a', 'b', 'c', 'd']`.

> **Watch out:** `cloned = items` does **not** copy — both variables refer to the same list object! Always use `items[:]` when you want an independent copy.

<!-- page -->

## Key Points

- `[expr for x in iterable]` builds a new list concisely in one expression.
- `items[:3]` slices the first 3 elements; `items[:]` makes a shallow copy.
