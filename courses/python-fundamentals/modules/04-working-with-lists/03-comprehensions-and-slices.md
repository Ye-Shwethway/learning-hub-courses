# List Comprehensions & Slicing

## List Comprehensions

A list comprehension builds a new list in one readable expression:

```python
cubes = [n ** 3 for n in range(1, 6)]  # [1, 8, 27, 64, 125]
```

## Slicing & Copying Lists

A slice `items[start:stop]` extracts a sublist from `start` up to (not including) `stop`:

- `items[:3]` — first three items
- `items[-3:]` — last three items
- `items[:]` — shallow **copy** of the entire list (essential when you need two independent lists, since `copy = items` only creates another reference to the same list!)
