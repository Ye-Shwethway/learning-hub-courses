# Case, Trimming, Padding & Splitting

> **Prerequisite:** This course assumes you have completed *Dart Fundamentals* (`dart-fundamentals`) and are comfortable with variables, collections, functions, and basic classes.

Strings in Dart are immutable sequences of UTF-16 code units. Rather than mutating a string in place, every transformation method returns a brand-new `String`.

## Changing Case & Trimming Whitespace

User input frequently arrives with inconsistent capitalization or stray whitespace:

```dart
final raw = '   Hello, Dart!   ';
final cleaned = raw.trim();          // 'Hello, Dart!'
final lower = cleaned.toLowerCase(); // 'hello, dart!'
final upper = cleaned.toUpperCase(); // 'HELLO, DART!'
```

Use `trimLeft()` or `trimRight()` when only one side should be stripped.

## Padding Strings

When formatting tabular output, invoice numbers, or clock displays, `padLeft` and `padRight` ensure a minimum width:

```dart
final seconds = 7.toString().padLeft(2, '0'); // '07'
final label = 'Item'.padRight(8, '.');        // 'Item....'
```

If the string is already at least as long as the requested width, it is returned unchanged.

## Splitting, Joining & Replacing

- `split(pattern)` breaks a string into a `List<String>`.
- `join(separator)` combines a `List<String>` back into a single string.
- `replaceAll(from, replace)` substitutes every match; `replaceFirst` substitutes only the first.

```dart
const csv = 'dart,flutter,server';
final parts = csv.split(',');      // ['dart', 'flutter', 'server']
final dashed = parts.join(' - ');  // 'dart - flutter - server'
```
