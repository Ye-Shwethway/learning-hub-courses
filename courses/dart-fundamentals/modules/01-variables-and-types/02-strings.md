# Working with Strings

A `String` is text: a sequence of characters. Strings are one of the most
used types in real programs.

## Creating strings

Use single or double quotes (they behave the same):

```dart
var a = 'Hello';
var b = "World";
```

## String interpolation

Put a variable's value inside a string with `$name`, or an expression
with `${...}`:

```dart
var name = 'Dart';
print('Hello, $name!');        // Hello, Dart!
print('Next year: ${2026 + 1}'); // Next year: 2027
```

## Useful properties and methods

```dart
var s = 'flutter rocks';
s.length;          // 13 — number of characters
s.isEmpty;         // false
s.toUpperCase();   // 'FLUTTER ROCKS'
s.toLowerCase();   // 'flutter rocks'
s.contains('rock'); // true
s.split(' ');      // ['flutter', 'rocks'] — a List of words
```

Methods return **new** strings — the original never changes:

```dart
var shout = s.toUpperCase();
print(s);      // still 'flutter rocks'
print(shout);  // 'FLUTTER ROCKS'
```

## Joining strings

Use `+` to concatenate, or interpolation (usually clearer):

```dart
var first = 'Dart';
var second = 'Lang';
print(first + ' ' + second);  // Dart Lang
print('$first $second');      // Dart Lang
```

## Key points

- Interpolate with `$variable` or `${expression}`.
- Strings are immutable: methods like `toUpperCase()` return new strings.
- `split(separator)` turns a string into a `List<String>`.
