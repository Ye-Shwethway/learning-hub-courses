# `while` Loops, `break` & `continue`

A `while condition:` loop repeats as long as `condition` stays `True`. Two loop controls refine its flow:
- **`break`** exits the loop immediately.
- **`continue`** skips the rest of the current iteration and jumps back to the `while` test.

```python
current = 0
odds = []
while current < 5:
    current += 1
    if current % 2 == 0:
        continue
    odds.append(current)
print(odds)
```

### Trace

1. `current = 0 < 5` -> `current` becomes `1`, odd -> appended (`[1]`).
2. `current = 1 < 5` -> `current` becomes `2`, even -> `continue` skips `append`.
3. `current = 2 < 5` -> `current` becomes `3`, odd -> appended (`[1, 3]`).
4. `current = 3 < 5` -> `current` becomes `4`, even -> skipped.
5. `current = 4 < 5` -> `current` becomes `5`, odd -> appended (`[1, 3, 5]`).
6. `current = 5 < 5` is `False` -> exits and prints `[1, 3, 5]`.

> **Watch out:** If you put `current += 1` *after* `continue`, an even number triggers `continue` without incrementing `current` — creating an **infinite loop**! Always advance your loop counter *before* `continue`.

<!-- page -->

## Key Points

- `while cond:` loops until `cond` becomes `False` or `break` runs.
- `break` exits the loop; `continue` skips only the current pass.
- Always ensure the loop condition eventually becomes `False`.
