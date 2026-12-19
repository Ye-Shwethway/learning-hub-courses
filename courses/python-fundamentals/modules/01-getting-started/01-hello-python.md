# Hello, Python!

Python runs source files saved with the **`.py`** extension from top to bottom, one line at a time. Unlike some languages, you do not need any boilerplate wrapper just to print a line of text.

## Printing Text With `print()`

Pass a **string literal** — text wrapped in matching single quotes (`'...'`) or double quotes (`"..."`) — to `print(...)`:

```python
print("Hello, Python!")
print("Ready to learn.")
```

### Trace

1. Line 1 runs `print("Hello, Python!")`, writing `Hello, Python!` to the console followed by a newline.
2. Line 2 runs `print("Ready to learn.")`, writing `Ready to learn.` on the next line.
3. Exact output:
   ```text
   Hello, Python!
   Ready to learn.
   ```

> **Watch out:** Python is **case-sensitive** — `Print("Hi")` fails with a `NameError` because the built-in function is lowercase `print`.

<!-- page -->

## Key Points

- Save Python source files with the `.py` extension.
- Call `print(...)` to write a line of output to the console.
- Wrap text in matching single (`'...'`) or double (`"..."`) quotes.
