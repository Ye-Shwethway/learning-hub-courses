# Lists & Maps

A **`List`** holds an ordered sequence of items inside square brackets `[...]`. Useful properties include `.first`, `.last`, `.length`, and zero-based indexing `list[0]`:

```dart
void main() {
  var fruits = ['apple', 'banana', 'cherry'];
  print(fruits.first);
  print(fruits.last);
  print(fruits.length);
}
```

### Trace

1. `fruits` stores three strings in order at indices `0`, `1`, and `2`.
2. `fruits.first` prints `apple`.
3. `fruits.last` prints `cherry`.
4. `fruits.length` prints `3`.

> **Watch out:** Calling `.first` or `.last` on an **empty** list `[]` throws a runtime `StateError`. Always check `.isEmpty` when a list might be empty.

<!-- page -->

## Maps (`Map<K, V>`)

A **`Map`** stores **key-value pairs** inside curly braces `{key: value}` — ideal for looking up values by name, like item prices:

```dart
void main() {
  var prices = {'tea': 3, 'cake': 5};
  print(prices['tea']);
  print(prices.values);
}
```

### Trace

1. `prices` maps `'tea'` to `3` and `'cake'` to `5`.
2. `prices['tea']` looks up `'tea'` and prints `3`.
3. `prices.values` yields `(3, 5)` — all the stored values.

<!-- page -->

## Stepping Through a Collection: `for-in` Preview

To add up every number in a list or every value in `prices.values`, use a `for (var item in collection)` loop (we will study all loop forms in detail in Module 04):

```dart
void main() {
  var nums = [2, 4, 6];
  var sum = 0;
  for (var n in nums) {
    sum += n;
  }
  print(sum);
}
```

### Trace

1. `sum` starts at `0`.
2. Iteration 1: `n = 2`, `sum` becomes `2`.
3. Iteration 2: `n = 4`, `sum` becomes `6`.
4. Iteration 3: `n = 6`, `sum` becomes `12`.
5. Loop finishes and prints `12`.

<!-- page -->

## Key Points

- `List<T>` stores ordered items (`[a, b]`) with `.first`, `.last`, `.length`, and `[index]`.
- `Map<K, V>` stores key-value pairs (`{'k': v}`) with `.keys` and `.values`.
- `for (var x in collection)` visits each element in turn.
