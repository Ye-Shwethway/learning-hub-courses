# Running Scripts & Reading Errors

When you run a script from a terminal (`python hello.py`), Python first checks your code's grammar (syntax) and then executes each statement.

## Reading Tracebacks

Every programmer hits errors — Python's error messages are your fastest debugging tool:

- **`SyntaxError`**: Python could not parse a line (for example, a missing closing quote or parenthesis).
- **`NameError`**: You used a name Python has not defined yet (often a typo such as `prnt` instead of `print`).

```python
# SyntaxError: missing closing quote
# print("Hello)

# NameError: misspelled function name
# prnt("Hello")
```

Always read the **last line** of a traceback first to see the error type and message, then look at the line number right above it.
