# Expressions & Arithmetic

Dart supports standard arithmetic (`+`, `-`, `*`, `/`) plus two integer-friendly operators you will use constantly:

- **`/`** always produces a `double` (even `10 / 2` gives `5.0`).
- **`~/`** performs **truncating integer division** — it divides and drops the fractional remainder (`23 ~/ 5` gives `4`).
- **`%`** (modulo) gives the **remainder** after whole division (`23 % 5` gives `3`).

```dart
void main() {
  var items = 17;
  var perBox = 5;
  print(items / perBox);
  print(items ~/ perBox);
  print(items % perBox);
}
```

### Trace

1. `17 / 5` computes exact decimal division -> prints `3.4`.
2. `17 ~/ 5` keeps only whole boxes -> prints `3`.
3. `17 % 5` gives the leftover items (`17 - 15`) -> prints `2`.

> **Watch out:** Writing `int boxes = 17 / 5;` fails to compile because `/` returns a `double`. Use `~/` whenever you want an `int` quotient.

<!-- page -->

## Operator Precedence

Multiplication and division (`*`, `/`, `~/`, `%`) run before addition and subtraction (`+`, `-`). Use parentheses `(...)` whenever you want to force a different order or make your intent obvious.

```dart
void main() {
  print(2 + 3 * 4);
  print((2 + 3) * 4);
}
```

### Trace

1. `2 + 3 * 4` computes `3 * 4 = 12` first, then `2 + 12` -> prints `14`.
2. `(2 + 3) * 4` computes `2 + 3 = 5` first, then `5 * 4` -> prints `20`.

<!-- page -->

## Key Points

- `/` always returns a `double`; use `~/` for integer division and `%` for the remainder.
- `*`, `/`, `~/`, `%` bind tighter than `+` and `-`; use parentheses to be explicit.
