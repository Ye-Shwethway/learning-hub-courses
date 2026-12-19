# Writing Functions

In Module 00 you learned the minimal function header so you could complete graded exercises. Now let's build full fluency with functions: multiple parameters, boolean return values, and arrow syntax.

## Multiple Parameters & Boolean Results

A function can accept several comma-separated parameters and return a `bool` using the equality check `==`:

```dart
int add(int a, int b) {
  return a + b;
}

bool isDivisibleByThree(int n) {
  return n % 3 == 0;
}
```

### Trace

1. `add(4, 9)` binds `a = 4`, `b = 9`, computes `4 + 9 = 13`, and returns `13`.
2. `isDivisibleByThree(9)` computes `9 % 3`, which is `0`. `0 == 0` evaluates to `true`, so it returns `true`.
3. `isDivisibleByThree(10)` computes `10 % 3 == 1`. `1 == 0` is `false`, so it returns `false`.

<!-- page -->

## Arrow Syntax (`=>`) for One-Expression Functions

When a function's body is a single `return expression;`, Dart lets you shorten it with `=>`:

```dart
int square(int n) => n * n;

void main() {
  print(square(5));
}
```

### Trace

1. `main()` calls `square(5)`.
2. `square` evaluates `5 * 5 = 25` and returns `25` directly.
3. `print(25)` writes `25` to the console.

> **Watch out:** Never write `return` after `=>` (`=> return n * n;` is a syntax error). The arrow `=>` *already* means "evaluate this single expression and return it."

<!-- page -->

## Key Points

- Functions group reusable logic with typed parameters and an explicit return type.
- Use `==` to compare values and return a `bool`.
- Use `=> expr;` as a clean shorthand for one-expression functions.
