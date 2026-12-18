# Functions as Values & Higher-Order Collections

In *Dart Fundamentals* you wrote named functions. In Dart, functions are **first-class objects**: you can assign a function to a variable, pass it as an argument to another function, or return a new function from a function.

## Anonymous Functions

An anonymous function omits the name:

```dart
final doubleIt = (int x) => x * 2;
print(doubleIt(6)); // 12
```

## Higher-Order Collection Methods

Dart collections expose powerful higher-order methods that accept functions:

- `map((e) => ...)` transforms each element into a new lazy `Iterable`.
- `where((e) => ...)` keeps only elements matching a predicate.
- `reduce((acc, e) => ...)` combines elements starting from the first element (throws on empty collections).
- `fold(initialValue, (acc, e) => ...)` combines elements safely starting from `initialValue` (works on empty collections and can return a different type).
- `sort((a, b) => ...)` sorts a `List` in place using a comparator returning negative, zero, or positive.

```dart
final prices = [12.5, 4.0, 8.5];
final total = prices.fold<double>(0.0, (sum, p) => sum + p);
```
