# Expressions & Arithmetic

An **expression** is any piece of code that evaluates to a value — from a
single number like `42` to a full calculation like `(10 + 5) * 2`.

## Arithmetic operators

Dart supports the standard math operators plus integer truncating division:

| Operator | Meaning | Example | Result |
| :--- | :--- | :--- | :--- |
| `+` | Addition | `7 + 3` | `10` |
| `-` | Subtraction | `7 - 3` | `4` |
| `*` | Multiplication | `7 * 3` | `21` |
| `/` | Decimal division | `7 / 2` | `3.5` |
| `~/` | Integer (truncating) division | `7 ~/ 2` | `3` |
| `%` | Remainder (modulo) | `7 % 2` | `1` |

Notice that `/` always produces a `double`, even when dividing two whole
numbers (`10 / 2` evaluates to `5.0`). Use `~/` when you want the whole-number
quotient.

## Operator precedence

Multiplication, division, and modulo bind tighter than addition and
subtraction. Use parentheses to make your intent unmistakable:

```dart
var a = 2 + 3 * 4;     // 14
var b = (2 + 3) * 4;   // 20
```

## Math functions in `dart:math`

Import `dart:math` when you need helpers like `min`, `max`, or `sqrt`:

```dart
import 'dart:math';

void main() {
  print(max(12, 25));  // 25
  print(sqrt(81));     // 9.0
}
```

## Key points

- `/` returns a `double`; `~/` truncates toward zero and returns an `int`.
- `%` gives the remainder after division — ideal for wrapping values or splitting minutes into hours.
- Parentheses clarify precedence and prevent subtle math bugs.
