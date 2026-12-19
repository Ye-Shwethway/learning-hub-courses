# Running Code & Reading Tracebacks

When Python cannot run your code, it prints a **traceback** — a short report naming the line number and the exact kind of error. Always read the **last line** of a traceback first!

## The Three Beginner Errors

1. **`SyntaxError`** — Python cannot parse the structure of your line (for example a missing closing quote `"Set` or mismatched quotes `'Hi"`).
2. **`NameError`** — Python sees a name it does not recognize (for example misspelling `print` as `prnt`).
3. **`IndentationError`** — unexpected leading spaces at the start of a top-level line.

```python
prnt("Ready")   # NameError: name 'prnt' is not defined
print("Set)     # SyntaxError: unterminated string literal
```

### Trace

1. Before running line 1, Python parses the whole file and flags `SyntaxError` on `print("Set)` because the closing `"` is missing.
2. Once the quote is fixed, Python executes line 1, looks up `prnt`, fails to find it, and raises `NameError`.
3. Fixing `prnt` to `print` lets both lines run cleanly.

> **Watch out:** Opening a string with `'` and closing it with `"` (`'No errors!"`) is a `SyntaxError` — the opening and closing quotes must match.

<!-- page -->

## Key Points

- Read the bottom line of a traceback first to see the error type and message.
- `SyntaxError` means broken punctuation/quotes; `NameError` means a misspelled or undefined name; `IndentationError` means stray leading spaces.
