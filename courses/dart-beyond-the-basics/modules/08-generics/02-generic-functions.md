# Creating Generic Functions

A standalone function or method can declare its own type parameter right after its name:

```dart
T? firstMatch<T>(List<T> items, bool Function(T) predicate) {
  for (final item in items) {
    if (predicate(item)) return item;
  }
  return null;
}
```

Dart infers `<T>` automatically from the arguments at the call site:

```dart
final hit = firstMatch([3, 8, 12], (n) => n > 5); // inferred as int?
```
