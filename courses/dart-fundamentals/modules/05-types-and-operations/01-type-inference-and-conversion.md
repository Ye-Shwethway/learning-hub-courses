# Type Inference & Conversion

Dart is **statically typed**: every variable has a known type checked before
your code runs. Even when you omit the type with `var`, Dart infers it once
from the initial value and enforces it from then on.

## Explicit conversion between numbers and strings

Dart does **not** silently convert a `double` into an `int` (which would lose
the decimal part) or a `String` into a number. Instead, you convert explicitly:

```dart
var price = 19.99;
var dollars = price.toInt();      // 19 (truncates fractional part)
var asDecimal = dollars.toDouble(); // 19.0
var label = dollars.toString();   // '19'
```

To parse numeric text coming from user input or files, use `int.parse` or
`double.parse`:

```dart
int count = int.parse('42');
double rate = double.parse('3.5');
```

## Mixed-type arithmetic

When an expression mixes an `int` and a `double` with `+`, `-`, `*`, or `/`,
Dart promotes the result to `double`:

```dart
var total = 42 + 3.5; // double: 45.5
```

## Key points

- Dart never silently truncates a `double` to an `int`; call `.toInt()` explicitly.
- Use `int.parse()` and `double.parse()` to convert numeric strings into numbers.
- Arithmetic mixing `int` and `double` produces a `double`.
