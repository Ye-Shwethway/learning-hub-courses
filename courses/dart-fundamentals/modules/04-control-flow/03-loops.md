# Loops: `while`, `do-while`, `for`, `break` & `continue`

Loops repeat a block of code while a condition remains true.

## Counted `for` Loops

A `for` loop packs initialisation, condition, and step onto one line:

```dart
void main() {
  for (var i = 3; i >= 1; i--) {
    print(i);
  }
  print('Go!');
}
```

### Trace

1. `i = 3`: `3 >= 1` is `true` -> prints `3`, then `i--` makes `i = 2`.
2. `i = 2`: `2 >= 1` is `true` -> prints `2`, then `i = 1`.
3. `i = 1`: `1 >= 1` is `true` -> prints `1`, then `i = 0`.
4. `i = 0`: `0 >= 1` is `false` -> loop exits and prints `Go!`.

<!-- page -->

## `while`, `do-while`, `break`, and `continue`

- **`while (cond)`** checks `cond` *before* each pass.
- **`do { ... } while (cond);`** runs the body **at least once**, then checks `cond`.
- **`break;`** exits the loop immediately.
- **`continue;`** skips the rest of the current iteration and jumps to the next pass.

```dart
void main() {
  for (var i = 1; i <= 4; i++) {
    if (i == 3) continue;
    print(i);
  }
}
```

### Trace

1. `i = 1`: prints `1`.
2. `i = 2`: prints `2`.
3. `i = 3`: `continue` skips `print(3)` and advances to `i = 4`.
4. `i = 4`: prints `4`.

> **Watch out:** In a `while` loop, always update the loop variable inside the body — forgetting to update it creates an infinite loop!

<!-- page -->

## Key Points

- Use `for` when you know the start, stop condition, and step size.
- `while` checks before running; `do-while` always runs at least once.
- `break` stops the loop; `continue` skips only the current iteration.
