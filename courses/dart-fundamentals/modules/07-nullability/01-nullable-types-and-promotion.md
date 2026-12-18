# Nullable Types & Type Promotion

`null` represents the absence of a value. In older languages, forgetting to
check for `null` caused crashes at run time. Dart's **sound null safety**
catches null mistakes at compile time instead.

## Non-nullable by default

By default, a type like `String` or `int` can **never** hold `null`. To allow
`null`, append `?` to the type:

```dart
String name = 'Dart';      // cannot be null
String? nickname = null;   // may hold a String or null
```

## Flow analysis & type promotion

Before calling a method on a nullable local variable, check `!= null`. Dart's
flow analyzer automatically **promotes** the local variable to its non-nullable
type inside that branch:

```dart
int safeLength(String? text) {
  if (text == null) return 0;
  return text.length; // Dart knows text is a non-null String here
}
```

## Key points

- Types are non-nullable by default; add `?` only when "no value" is meaningful.
- Checking `if (x != null)` promotes a local variable `x` from `T?` to `T`.
- Returning early on `null` keeps functions flat and readable.
