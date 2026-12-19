# How Exercises Work: Writing a Function

In this course, you will meet two kinds of coding exercises:

1. **Full-program exercises** — you write `void main() { ... }` and `print(...)` the expected output.
2. **Function exercises** — you write **one named function** (no `main()`), and Learning Hub's automated grader imports your file and calls your function with several test inputs.

Because you will write function exercises starting in the very next module (long before our deep-dive Functions module), here is the tiny 4-part anatomy you need right now.

<!-- page -->

## Anatomy of a Minimal Function

A basic Dart function has four parts:

```dart
int doubleNumber(int n) {
  return n * 2;
}
```

1. **Return type** (`int`): the type of value the function hands back (`int`, `double`, `String`, `bool`, etc.).
2. **Function name** (`doubleNumber`): the exact name the grader will call.
3. **Typed parameters** (`(int n)`): the inputs passed in, each with a type and a name.
4. **`return` statement** (`return n * 2;`): hands the computed answer back to the caller and exits the function.

### Trace

Suppose the grader calls `doubleNumber(5)`:
1. Parameter `n` receives the value `5`.
2. `n * 2` evaluates to `10`.
3. `return 10;` sends `10` back to the grader, which checks `10 == 10` and marks the test passed.

<!-- page -->

## Why You Don't Write `main()` in Function Exercises

For function exercises, the starter code gives you the exact function header — for example `String greet(String name) { ... }` — with **no `main()`**. The grader supplies its own `main()` in a separate test file that imports your solution.

> **Watch out:** Do **not** add `void main()` to a function exercise — and do **not** `print(...)` the answer instead of using `return`. If you only `print`, your function returns the empty placeholder value and the grader will fail it.

<!-- page -->

## Key Points

- A minimal function has a return type, a name, typed parameters `(Type name)`, and a `return` statement.
- In function exercises, keep the starter header, return the result, and do not write `main()`.
- We will explore functions in much greater depth (optional parameters, closures, arrow syntax) in Module 03.
