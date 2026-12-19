# First-Class Functions, Closures & Arrow Syntax

In Dart, functions are **first-class values**: you can store a function in a variable, pass it as an argument to another function, or return it from a function.

## Function Parameters (`ReturnType Function(ParamType)`)

```dart
int applyTwice(int value, int Function(int) transform) {
  return transform(transform(value));
}

void main() {
  print(applyTwice(3, (x) => x + 2));
}
```

### Trace

1. `applyTwice` receives `value = 3` and `transform = (x) => x + 2`.
2. Inner call: `transform(3)` returns `5`.
3. Outer call: `transform(5)` returns `7`.
4. `print(7)` outputs `7`.

<!-- page -->

## Closures: Capturing Enclosing Variables

An anonymous function that reads or modifies a variable from its enclosing scope is called a **closure** — it remembers that variable even after the outer function returns:

```dart
int Function(int) makeAdder(int step) {
  return (int x) => x + step;
}

void main() {
  var addTen = makeAdder(10);
  print(addTen(5));
}
```

### Trace

1. `makeAdder(10)` creates an anonymous function that captures `step = 10`.
2. `addTen(5)` runs `5 + 10` using the remembered `step` -> prints `15`.

> **Watch out:** Passing `transform` (without `()`) passes the function itself; writing `transform()` *calls* it immediately.

<!-- page -->

## Checking Divisors With a Counted `for` Loop (Control Flow Preview)

In `isPrime(int n)`, you check whether any divisor `d` from `2` up to `d * d <= n` divides `n` evenly (`n % d == 0`). A counted `for` loop (covered in full in Module 04) makes that clean:

```dart
bool hasSmallDivisor(int n) {
  for (var d = 2; d * d <= n; d++) {
    if (n % d == 0) return true;
  }
  return false;
}
```

### Trace

1. For `n = 9`: `d = 2` (`9 % 2 == 1`, continue); `d = 3` (`3 * 3 <= 9` is true, `9 % 3 == 0` -> returns `true`).
2. For `n = 7`: `d = 2` (`7 % 2 == 1`); `d = 3` (`3 * 3 = 9 <= 7` is false, loop ends -> returns `false`).

<!-- page -->

## Key Points

- Functions can be passed as parameters with types like `int Function(int)`.
- A **closure** captures and remembers variables from its enclosing lexical scope.
- Use `for (var d = 2; d * d <= n; d++)` to test candidate divisors cleanly.
