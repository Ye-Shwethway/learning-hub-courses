# Sets & Collection Operators

You already know `List` (ordered, duplicates allowed) and `Map` (key-value
pairs). Dart's third core collection is **`Set`**, paired with expressive
collection syntax for building lists and sets declaratively.

## `Set<T>` — unique elements

A `Set` stores **unique** values with fast membership checks (`contains`) and
built-in set algebra:

```dart
final a = {1, 2, 3};
final b = {3, 4, 5};
print(a.union(b));        // {1, 2, 3, 4, 5}
print(a.intersection(b)); // {3}
print(a.difference(b));   // {1, 2}
```

Use `<String>{}` for an empty `Set` (bare `{}` creates an empty `Map`).

## Spread (`...`), collection `if`, and collection `for`

Dart lets you compose collections directly inside literal brackets:

```dart
final extra = ['kiwi'];
final includePear = true;
final basket = [
  'apple',
  ...extra,
  if (includePear) 'pear',
  for (var n in [1, 2]) 'item-$n',
];
```

Use `...?nullableList` (null-aware spread) when the spread collection might be
`null`.

## Key points

- `Set` enforces uniqueness and supports `union`, `intersection`, and `difference`.
- Spread (`...` / `...?`) unpacks one collection inside another.
- Collection `if` and collection `for` build dynamic lists and sets without imperative `.add()` loops.
