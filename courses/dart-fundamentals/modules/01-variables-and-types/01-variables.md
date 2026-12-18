# Declaring Variables

A **variable** is a named box that holds a value. In Dart you declare a
variable, give it a value, and later read or change that value by name.

## `var` — let Dart infer the type

```dart
var name = 'Dart';   // Dart infers String
var year = 2026;     // Dart infers int
```

Once inferred, the type is fixed: `year = 'hello'` is an error, because
`year` is an `int`.

## Explicit types

You can also state the type yourself:

```dart
String city = 'Yangon';
int age = 30;
double price = 9.5;
bool isOpen = true;
```

Common built-in types: `int` (whole numbers), `double` (decimals),
`String` (text), `bool` (`true` / `false`).

## `final` and `const`

- `final` — set once, never changed afterwards (the value may be computed
  at run time).
- `const` — a compile-time constant.

```dart
final today = DateTime.now();  // fine: known at run time
const pi = 3.14159;            // fine: known at compile time
```

Trying to reassign a `final` or `const` variable is a compile error.

## Printing values

`print()` writes a line to the console — you will use it in almost every
exercise:

```dart
void main() {
  var language = 'Dart';
  print(language);   // Dart
}
```

Every Dart program starts running at `main()`.

## Key points

- `var` infers the type from the first value; the type then stays fixed.
- Use explicit types when the intent is not obvious from the value.
- `final` = assign once. `const` = compile-time constant.
