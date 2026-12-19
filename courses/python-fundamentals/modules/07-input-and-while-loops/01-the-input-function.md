# Understanding `input()`, Parsing & Modulo

In interactive terminal programs, `input(prompt)` pauses execution and returns whatever the user types as a **`str`**:

```python
raw_age = input("How old are you? ")
age = int(raw_age)  # convert text to integer before numeric comparison
```

Because `input()` always returns a string, converting with `int()` or `float()` is essential before doing math or comparisons (such as checking `number % 10 == 0`).

> **Note for exercises in this workspace:** The runner executes scripts non-interactively, so you will write functions that accept the raw input strings as parameters — practicing the exact same parsing and validation logic!
