# `while` Loops, Flags, `break` & `continue`

A `while` loop repeats as long as its condition stays `True`:

```python
count = 1
while count <= 5:
    print(count)
    count += 1
```

## Controlling Loops

- **Flag variable**: `active = True` lets multiple conditions stop a loop cleanly.
- **`break`**: exits the loop immediately.
- **`continue`**: skips the rest of the current iteration and jumps back to the loop condition.
- Always ensure the loop condition eventually becomes `False` to avoid an infinite loop.
