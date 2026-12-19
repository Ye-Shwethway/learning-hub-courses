# Sets & Collection Operators

A **`Set<T>`** is an unordered collection of **unique** items — duplicates are automatically ignored. Sets excel at membership tests and set math such as `.intersection(...)` and `.union(...)`:

```dart
void main() {
  var a = {'dart', 'flutter', 'sql'};
  var b = {'sql', 'python', 'dart'};
  print(a.intersection(b));
}
```

### Trace

1. `a` holds 3 unique tags; `b` holds 3 unique tags.
2. `a.intersection(b)` keeps only elements present in **both** sets -> prints `{dart, sql}`.

> **Watch out:** Empty `{}` creates a **`Map`**, not a `Set`! To create an empty `Set<String>`, always write `<String>{}`.

<!-- page -->

## Spread (`...`) and Collection `if`

Dart lets you build lists declaratively using two handy operators inside `[...]`:
- **`...otherList`** unpacks every element of `otherList` into the new list.
- **`if (cond) value`** includes `value` only when `cond` is `true`.

```dart
void main() {
  var extras = ['B', 'C'];
  var showEnd = true;
  var letters = ['A', ...extras, if (showEnd) 'Z'];
  print(letters);
}
```

### Trace

1. `'A'` is placed first.
2. `...extras` unpacks `'B'` and `'C'` inline.
3. Because `showEnd` is `true`, `'Z'` is appended.
4. `print(letters)` outputs `[A, B, C, Z]`.

<!-- page -->

## Key Points

- `Set<T>` stores unique values and supports `.intersection()` and `.union()`.
- Write `<String>{}` (not `{}`) for an empty set.
- Use `...` to unpack one collection into another, and `if (cond)` inside a list literal for conditional items.
