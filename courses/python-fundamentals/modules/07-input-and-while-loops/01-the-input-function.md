# The `input()` Function & `int()` Parsing

In interactive scripts, `input("How many people? ")` pauses the program and returns whatever the user typed — **always as a `str`**, even when they type digits like `42`!

Because our automated grader runs non-interactively, our exercises pass the raw input string as a function argument so you practice the exact same `int(...)` conversion:

```python
raw = "10"
size = int(raw)
if size > 8:
    print("Wait for a table.")
else:
    print("Your table is ready.")
```

### Trace

1. `raw` is the string `"10"`.
2. `int(raw)` converts `"10"` into the integer `10`.
3. `10 > 8` is `True` -> prints `Wait for a table.`.

> **Watch out:** Comparing a string directly to an integer (`"10" > 8`) raises a `TypeError` in Python, and comparing two numeric strings (`"9" > "10"`) compares alphabetically (`True`!). Always convert with `int(...)` before doing math or numeric comparisons.

<!-- page -->

## Key Points

- `input()` always returns a `str` — never an `int` or `float`.
- Convert numeric text with `int(raw)` before comparing or using `%`.
