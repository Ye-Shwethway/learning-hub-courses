# First-Class Functions, Closures & Arrow Syntax

In Dart, functions are **first-class values**: you can store them in variables,
pass them as arguments to other functions, and return them from functions.

## Anonymous functions and callbacks

An **anonymous function** has no name and is often passed directly as a
callback:

```dart
int applyOnce(int value, int Function(int) step) {
  return step(value);
}

var doubled = applyOnce(5, (n) {
  return n * 2;
});
```

## Closures

An anonymous function automatically captures variables from the surrounding
scope where it was created. That combination of a function and its captured
environment is called a **closure**:

```dart
int Function(int) makeAdder(int bonus) {
  return (int x) => x + bonus; // remembers `bonus`
}
```

## Arrow syntax (`=>`)

When a function body is a single expression, replace `{ return expr; }` with
`=> expr;`:

```dart
int triple(int n) => n * 3;
```

## Key points

- Dart functions can be stored in variables and passed as arguments (`int Function(int)`).
- Closures capture variables from their enclosing scope.
- Use `=>` shorthand for single-expression functions and callbacks.
