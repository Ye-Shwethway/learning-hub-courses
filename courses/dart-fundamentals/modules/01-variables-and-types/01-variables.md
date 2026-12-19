# Declaring Variables

A **variable** is a named box in memory that holds a value. Every value in Dart has a **type** — such as `int` (whole numbers), `double` (decimals), `String` (text), or `bool` (`true`/`false`).

You can either write the type explicitly or let Dart infer it with `var`:

```dart
void main() {
  String city = 'Yangon';
  var age = 28;
  age = 29;
  print(city);
  print(age);
}
```

### Trace

1. `city` is declared as a `String` holding `'Yangon'`.
2. `var age = 28;` infers `int` from `28`.
3. `age = 29;` updates `age` to `29`.
4. The program prints `Yangon` on line 1 and `29` on line 2.

> **Watch out:** Once `var age = 28;` infers `int`, you cannot later assign `age = 'twenty-nine';` — Dart is statically typed, so a variable's type is locked at declaration.

<!-- page -->

## Immutability: `final` and `const`

When a value should **never be reassigned**, prefer `final` or `const` instead of `var`:

- **`const`**: known at **compile time** before the program ever runs (for example `const pi = 3.14;`).
- **`final`**: assigned **once at runtime**, then locked forever (for example a value computed from another variable or read when the program runs).

```dart
void main() {
  const pi = 3.14;
  final radius = 2;
  final area = pi * radius * radius;
  print(area);
}
```

### Trace

1. `pi` is a compile-time constant `3.14`.
2. `radius` is locked to `2`.
3. `area` computes `3.14 * 2 * 2 = 12.56` and locks that result.
4. `print(area)` outputs `12.56`.

<!-- page -->

## Putting Variables Inside Text: String Interpolation

To insert a variable's value directly inside a string, put `$` in front of the variable name (`$name`). For an expression (like math or a method call), wrap it in `${...}`:

```dart
void main() {
  var language = 'Dart';
  var version = 3;
  print('$language version $version');
  print('Next: ${version + 1}');
}
```

### Trace

1. `language` holds `'Dart'` and `version` holds `3`.
2. `'$language version $version'` replaces `$language` with `Dart` and `$version` with `3`, printing `Dart version 3`.
3. `'Next: ${version + 1}'` evaluates `3 + 1` to `4` first, printing `Next: 4`.

> **Watch out:** If you write `'$version + 1'` without braces, Dart prints `3 + 1` as literal text instead of `4`. Use `${...}` whenever you interpolate anything more than a single variable name.

<!-- page -->

## Key Points

- Use `var` (or an explicit type like `int`, `double`, `String`) for values that change.
- Use `const` for compile-time constants and `final` for values set once at runtime.
- Use `$variable` or `${expression}` to embed values inside a string.
