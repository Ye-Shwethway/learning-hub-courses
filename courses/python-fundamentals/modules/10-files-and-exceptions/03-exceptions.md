# Handling Exceptions with `try-except-else`

Exceptions let your program recover cleanly from runtime problems like dividing by zero, bad numeric input, or missing files:

```python
try:
    result = int(a) / int(b)
except ZeroDivisionError:
    print("Cannot divide by zero.")
except ValueError:
    print("Please provide valid numbers.")
else:
    print(f"Result: {result}")
```

The `else` block runs **only** when the `try` block succeeded with no exception. Use `pass` inside an `except` block only when failing silently is genuinely desired.
