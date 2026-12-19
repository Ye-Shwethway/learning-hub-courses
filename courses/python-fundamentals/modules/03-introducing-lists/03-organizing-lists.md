# Organizing Lists & Joining Text

Python gives you two ways to sort a list — and knowing the difference prevents a classic bug:

- **`sorted(items)`** returns a **brand-new** sorted list and leaves `items` untouched (pass `reverse=True` for descending order).
- **`items.sort()`** sorts `items` **in place** and returns **`None`**.
- **`items.reverse()`** reverses `items` in place; **`len(items)`** returns the number of elements.

```python
nums = [3, 1, 4, 2]
desc = sorted(nums, reverse=True)
print(desc)
print(nums)
print(len(nums))
```

### Trace

1. `sorted(nums, reverse=True)` builds a new list `[4, 3, 2, 1]` without touching `nums`.
2. Line 3 prints `[4, 3, 2, 1]`.
3. Line 4 prints `[3, 1, 4, 2]` (original unchanged).
4. Line 5 prints `4`.

> **Watch out:** Writing `ordered = nums.sort()` sets `ordered` to **`None`**! Use `sorted(nums)` whenever you want a new sorted list returned.

<!-- page -->

## Turning a List of Strings Into One String: `', '.join(...)`

To combine a list of strings with a separator (like a comma and space), call `.join(list_of_strings)` on the **separator string**:

```python
places = ['Kyoto', 'Bagan', 'Oslo']
line = f"{len(places)} places: " + ', '.join(sorted(places))
print(line)
```

### Trace

1. `sorted(places)` produces `['Bagan', 'Kyoto', 'Oslo']`.
2. `', '.join(...)` places `', '` between each element -> `'Bagan, Kyoto, Oslo'`.
3. Combined with `f"{len(places)} places: "` -> prints `3 places: Bagan, Kyoto, Oslo`.

> **Watch out:** `.join()` is called on the **separator string**, not on the list! Write `', '.join(places)`, never `places.join(', ')`.

<!-- page -->

## Key Points

- Use `sorted(items, reverse=True)` for a new sorted list; `items.sort()` mutates in place and returns `None`.
- Use `len(items)` to count elements and `', '.join(words)` to join a list of strings.
