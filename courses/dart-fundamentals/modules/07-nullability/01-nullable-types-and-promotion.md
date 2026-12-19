# Nullable Types & Type Promotion

By default in Dart, **no variable can hold `null`**. Writing `String name = null;` is a compile-time error. To allow a missing value, add `?` to the type (`String?`, `int?`):

```dart
void main() {
  String? nickname;
  print(nickname);
  nickname = 'Kai';
  print(nickname);
}
```

### Trace

1. `String? nickname;` defaults to `null` because it is nullable -> prints `null`.
2. `nickname = 'Kai';` assigns a `String` -> prints `Kai`.

<!-- page -->

## Flow Analysis & Type Promotion

You cannot call `.length` directly on a `String?` because it might be `null`. Once you check `if (text == null) return 0;` (or `if (text != null)`), Dart's flow analysis **promotes** `text` from `String?` to non-nullable `String`:

```dart
int safeLength(String? text) {
  if (text == null) {
    return 0;
  }
  return text.length;
}
```

### Trace

1. `safeLength(null)`: `text == null` is `true` -> returns `0` immediately.
2. `safeLength('Dart')`: `text == null` is `false`; Dart promotes `text` to `String` -> returns `4`.

> **Watch out:** Type promotion works automatically on **local variables and parameters**, but not on mutable class fields (because a getter could return a different value on the second read). Copy a nullable field into a local `final` variable first.

<!-- page -->

## Key Points

- Types are non-nullable by default; append `?` (`String?`, `int?`) to allow `null`.
- Checking `if (x == null)` or `if (x != null)` promotes a local variable or parameter to non-nullable.
