# Higher-Order Collection Methods

Dart collections offer declarative **higher-order methods** that accept a
function and transform, filter, or combine elements cleanly in pipelines:

- **`map((e) => ...)`** — transforms every element into a new value (returns a
  lazy `Iterable`; call `.toList()` when you want a `List`).
- **`where((e) => condition)`** — keeps only elements where the predicate
  returns `true`.
- **`fold(initial, (acc, e) => ...)`** — combines all elements into a single
  value starting from `initial` (safe even on empty lists!).
- **`reduce((acc, e) => ...)`** — like `fold`, but uses the first element as
  the starting accumulator (throws on empty collections).

## Chaining a pipeline

```dart
final scores = [45, 82, 91, 60, 77];
final passingBonus = scores
    .where((s) => s >= 60)
    .map((s) => s + 5)
    .toList(); // [87, 96, 65, 82]
```

## Key points

- `where` filters, `map` transforms, and `fold` / `reduce` aggregates.
- `map` and `where` return lazy `Iterable`s — call `.toList()` or `.toSet()` to materialize them.
- Prefer `fold` over `reduce` whenever the collection might be empty.
