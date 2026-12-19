# Higher-Order Collection Methods

Instead of writing manual `for` loops to filter, transform, or combine lists, Dart collections provide concise **higher-order methods** that accept a tiny inline rule (a **callback**, written `(x) => expression` — we will study arrow functions in full in Module 03).

For example, `(n) => n * 2` means: *"take one element `n` and return `n * 2`."*

<!-- page -->

## Filtering With `.where(...)`

`.where(test)` keeps only the elements for which the test returns `true`. It returns a lazy `Iterable`, so call `.toList()` at the end when you need a `List`.

```dart
void main() {
  var words = ['hi', 'dart', 'ok', 'code'];
  var longWords = words.where((w) => w.length >= 4).toList();
  print(longWords);
}
```

### Trace

1. `'hi'` has length `2` (`false` -> skipped).
2. `'dart'` has length `4` (`true` -> kept).
3. `'ok'` has length `2` (`false` -> skipped).
4. `'code'` has length `4` (`true` -> kept).
5. `.toList()` collects the kept elements into `['dart', 'code']` and prints `[dart, code]`.

<!-- page -->

## Transforming With `.map(...)` and Chaining

`.map(transform)` applies a rule to every element and produces a new `Iterable` of transformed values. You can chain `.where(...)` straight into `.map(...)`, finishing with `.toList()`:

```dart
void main() {
  var words = ['hi', 'dart', 'code'];
  var result = words
      .where((w) => w.length >= 4)
      .map((w) => w.toUpperCase())
      .toList();
  print(result);
}
```

### Trace

1. `.where(...)` narrows `['hi', 'dart', 'code']` down to `('dart', 'code')`.
2. `.map((w) => w.toUpperCase())` transforms `'dart'` -> `'DART'` and `'code'` -> `'CODE'`.
3. `.toList()` materialises the final list `['DART', 'CODE']` and prints `[DART, CODE]`.

> **Watch out:** Forgetting `.toList()` leaves you with a lazy `Iterable<String>` instead of a `List<String>`, causing a compile error if your function promises to return `List<String>`.

<!-- page -->

## Combining Into One Value: `.fold(...)` vs `.reduce(...)`

Both `.fold` and `.reduce` collapse a list into a single result by updating an accumulator step by step:

- **`.fold(initialValue, (acc, elem) => ...)`** starts from `initialValue`, so it works safely even on an **empty** list (returning `initialValue`).
- **`.reduce((acc, elem) => ...)`** starts from the first element — it **throws a `StateError`** on an empty list!

```dart
void main() {
  var nums = [2, 3, 4];
  var product = nums.fold(1, (acc, n) => acc * n);
  var sum = nums.reduce((acc, n) => acc + n);
  print(product);
  print(sum);
}
```

### Trace

1. `fold`: starts with `acc = 1`. Step 1: `1 * 2 = 2`. Step 2: `2 * 3 = 6`. Step 3: `6 * 4 = 24` -> prints `24`.
2. `reduce`: starts with `acc = 2` (first element). Step 1: `2 + 3 = 5`. Step 2: `5 + 4 = 9` -> prints `9`.

> **Watch out:** Never call `.reduce` on a list that might be empty — prefer `.fold` with a sensible starting value (`0` for sums, `1` for products).

<!-- page -->

## Key Points

- `(x) => expr` is a compact inline callback rule passed to collection methods.
- `.where(...)` filters, `.map(...)` transforms, and `.toList()` turns the lazy `Iterable` back into a `List`.
- `.fold(initial, ...)` is safe on empty lists; `.reduce(...)` throws on an empty list.
