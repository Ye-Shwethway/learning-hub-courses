# Type Inference & Conversion

Dart does **not** implicitly convert between `int`, `double`, and `String`. You convert explicitly using clear, readable methods:

## Parsing Strings Into Numbers

- `int.parse('42')` converts `'42'` into the integer `42`.
- `double.parse('3.5')` converts `'3.5'` into the decimal `3.5`.

```dart
void main() {
  var count = int.parse('10');
  var bonus = double.parse('2.5');
  print(count + bonus);
}
```

### Trace

1. `count` becomes `10` (`int`).
2. `bonus` becomes `2.5` (`double`).
3. Adding an `int` and a `double` produces `12.5` (`double`) -> prints `12.5`.

<!-- page -->

## Converting Between `double` and `int`

Call `.toInt()` on a `double` to truncate (drop) the decimal part, or `.toDouble()` on an `int`:

```dart
void main() {
  double price = 19.99;
  print(price.toInt());
  print(5.toDouble());
}
```

### Trace

1. `19.99.toInt()` drops `.99` (it truncates toward zero, it does **not** round!) -> prints `19`.
2. `5.toDouble()` converts `5` to `5.0` -> prints `5.0`.

> **Watch out:** `.toInt()` truncates (`19.99.toInt() == 19`), whereas `.round()` rounds to the nearest integer (`20`). Also, `int.parse('abc')` throws a `FormatException` — use `int.tryParse(...)` when input might be invalid.

<!-- page -->

## Key Points

- Use `int.parse(...)` and `double.parse(...)` to convert numeric text into numbers.
- Use `.toInt()` to drop decimals and `.toDouble()` to widen an integer.
- Dart never silently converts strings to numbers.
