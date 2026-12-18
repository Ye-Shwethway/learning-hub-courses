# Loops: `while`, `do-while`, `for`, `break` & `continue`

Loops let you repeat a block of code without duplicating lines.

## `while` and `do-while`

A `while` loop checks its condition **before** each iteration (so it may run
zero times). A `do-while` loop checks **after** the body, guaranteeing at least
one execution:

```dart
var attempts = 0;
while (attempts < 3) {
  attempts++;
}
```

## `for` loops

When you know the starting point, stopping condition, and step size, a `for`
loop keeps all three together:

```dart
for (var i = 1; i <= 3; i++) {
  print(i);
}
```

Variables declared inside a loop header or `{ ... }` block live only inside
that **scope** and disappear once the block ends.

## Controlling iterations: `break` and `continue`

- `break` exits the enclosing loop immediately.
- `continue` skips the rest of the current iteration and jumps straight to the
  next iteration.

## Key points

- `while` tests before running; `do-while` always runs at least once.
- `for` loops are ideal for counted sequences and ranges.
- `break` stops the loop; `continue` skips only the current pass.
