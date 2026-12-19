# Handling Exceptions With `try` / `except`

Instead of letting bad user input (`int('abc')` -> `ValueError`) or a missing file (`FileNotFoundError`) crash your program, wrap the risky call in **`try` / `except`**:

```python
def safe_add(a, b):
    try:
        return int(a) + int(b)
    except ValueError:
        return None

print(safe_add('4', '5'))
print(safe_add('4', 'oops'))
```

### Trace

1. `safe_add('4', '5')`: `int('4') + int('5')` succeeds -> returns and prints `9`.
2. `safe_add('4', 'oops')`: `int('oops')` raises `ValueError` -> jumps to `except ValueError:` and returns `None`.

When you intentionally want to ignore an exception and move on, write **`pass`** inside the `except` block.

> **Watch out:** Catch **specific** exception types (`ValueError`, `FileNotFoundError`) rather than a bare `except:` — catching everything blindly can hide real typos or bugs!

<!-- page -->

## Key Points

- Wrap risky operations in `try:` and handle specific failures in `except SpecificError:`.
- `ValueError` handles bad conversions; `FileNotFoundError` handles missing files.
- Use `pass` inside `except` when silent failure is genuinely desired.
