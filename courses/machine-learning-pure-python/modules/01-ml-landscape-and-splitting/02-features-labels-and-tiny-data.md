# Features (`X`), Labels (`y`) & Tiny Plain-Python Tables

Without NumPy or pandas, a dataset is simply a list of dictionaries or a list of lists:

```python
rows = [
    {"hours": 2.0, "practice": 3, "passed": 0},
    {"hours": 5.0, "practice": 8, "passed": 1},
]
```

Separating inputs from targets produces:
- **`X`**: a list of feature rows `[[2.0, 3], [5.0, 8]]` (one inner list per example)
- **`y`**: a flat list of labels `[0, 1]`

Working on small datasets you can read whole lets you trace every number by hand before scaling up.
