# `late` Variables & Null Safety in Collections

## Nullable Elements vs Nullable Lists

Notice where the `?` sits in a collection type — the two meanings are completely different:
- **`List<int?>`**: the list itself is **always non-null**, but individual elements inside it may be `null` (`[1, null, 3]`).
- **`List<String>?`**: the list variable itself may be **`null`**, while any elements inside a non-null list are guaranteed non-null `String`s.

```dart
int sumNonNull(List<int?> values) {
  var total = 0;
  for (final v in values) {
    if (v != null) total += v;
  }
  return total;
}
```

### Trace

1. Given `[2, null, 5]`: `v = 2` (non-null -> `total = 2`); `v = null` (skipped); `v = 5` (non-null -> `total = 7`).
2. Returns `7`.

<!-- page -->

## Null-Aware Indexing (`?[0]`) and `late`

- On a nullable list `List<int>? items`, write `items?[0]` to read index `0` safely (returns `null` if `items` is `null`).
- The **`late`** modifier promises Dart "this non-nullable variable will be assigned before it is first read."

```dart
String firstOrDefault(List<String>? items, String fallback) {
  if (items == null || items.isEmpty) return fallback;
  return items.first;
}
```

### Trace

1. `firstOrDefault(null, 'none')`: `items == null` is `true` -> returns `'none'`.
2. `firstOrDefault([], 'none')`: `items.isEmpty` is `true` -> returns `'none'`.
3. `firstOrDefault(['a', 'b'], 'none')`: returns `'a'`.

> **Watch out:** Reading a `late` variable before assigning it throws a `LateInitializationError` at runtime. Only use `late` when you genuinely guarantee initialisation before first read.

<!-- page -->

## Key Points

- `List<int?>` has nullable elements; `List<int>?` is a nullable list.
- Use `items?[0]` for null-safe indexing on a nullable list.
- Check `items == null || items.isEmpty` before accessing `items.first`.
