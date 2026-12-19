# Comments & The Zen of Python

Anything after a `#` on a line is a **comment** that Python ignores. Good comments explain *why* a choice was made rather than restating obvious syntax, and `#` also lets you temporarily silence debug `print` lines:

```python
total = 6 * 7
# print("DEBUG: checking total")
print(f"Total: {total}")
```

### Trace

1. Line 1 sets `total = 42`.
2. Line 2 starts with `#`, so Python skips it completely.
3. Line 3 prints `Total: 42`.

<!-- page -->

## The Zen of Python

Python's design philosophy (viewable anytime via `import this`) prizes clarity over cleverness:
- **Simple is better than complex.**
- **Readability counts.**
- **Explicit is better than implicit.**

Write straightforward code that another person — or your future self next month — can read in seconds.

<!-- page -->

## Key Points

- `#` starts a single-line comment ignored by Python.
- Write clear, simple, readable code rather than clever one-liners.
