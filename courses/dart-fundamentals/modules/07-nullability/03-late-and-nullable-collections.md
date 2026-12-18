# `late` Variables & Null Safety in Collections

Null safety also governs delayed initialization and collections that may
themselves be `null` or contain `null` elements.

## `late` initialization

Marking a non-nullable variable `late` promises Dart *"I will assign this
before anyone reads it."* Reading a `late` variable before initialization throws
a `LateInitializationError`. When given an initializer (`late final data =
computeHeavy();`), `late` also makes initialization **lazy** — `computeHeavy()`
only runs the first time `data` is read.

## Nullable list vs list of nullable elements

Watch where the `?` sits:

- `List<int>? numbers` — the **list itself** can be `null`, but every element
  inside it is a non-null `int`. Use `?[]` to index safely (`numbers?[0]`).
- `List<int?> numbers` — the list always exists, but individual **elements**
  can be `null`.
- `List<int?>? numbers` — both the list and its elements can be `null`.

```dart
int firstOrZero(List<int>? items) {
  if (items == null || items.isEmpty) return 0;
  return items.first;
}
```

## Key points

- Use `late` sparingly — only when initialization must happen after construction or lazily.
- `List<T>?` (nullable list) and `List<T?>` (nullable elements) mean different things.
- Use `?[]` and `...?` to index or spread nullable collections safely.
