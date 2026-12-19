# Mixins & Extension Methods

## Sharing Behaviour Across Unrelated Classes With `mixin` & `with`

Because a class can only `extends` one parent, Dart provides **`mixin`** to share reusable methods across multiple classes using **`with`**:

```dart
mixin Timestamped {
  String stamp(String msg) => '[LOG] $msg';
}

class Logger with Timestamped {}

void main() {
  print(Logger().stamp('started'));
}
```

### Trace

1. `Logger` mixes in `Timestamped`, gaining `stamp(...)`.
2. `Logger().stamp('started')` returns `'[LOG] started'` -> prints `[LOG] started`.

<!-- page -->

## Adding Helpers to Existing Types With `extension`

An **`extension`** adds new methods to a type you don't own (such as `String` or `int`), using `this` to refer to the receiver value. Combined with `substring(1)` (everything from index 1 onward):

```dart
extension StringTitleCase on String {
  String capitalize() {
    if (isEmpty) return '';
    return this[0].toUpperCase() + substring(1);
  }
}

void main() {
  print('dart'.capitalize());
}
```

### Trace

1. `'dart'.isEmpty` is `false`.
2. `this[0].toUpperCase()` gives `'D'`; `substring(1)` gives `'art'`.
3. Concatenating returns `'Dart'` -> prints `Dart`.

> **Watch out:** Always guard `if (isEmpty) return '';` before reading `this[0]` or `substring(1)`, otherwise calling `.capitalize()` on `''` throws a `RangeError`.

<!-- page -->

## Key Points

- Define reusable capability blocks with `mixin Name { ... }` and attach them via `class C with Name`.
- Use `extension Name on Type` to add clean helper methods to built-in types like `String`.
