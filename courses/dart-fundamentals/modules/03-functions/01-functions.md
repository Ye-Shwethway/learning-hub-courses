# Writing Functions

A **function** is a named, reusable block of code. It can take inputs
(**parameters**) and produce an output (the **return value**).

## Defining and calling

```dart
int add(int a, int b) {
  return a + b;
}

void main() {
  var result = add(2, 3);  // result is 5
  print(result);
}
```

- `int` before the name is the **return type** — what the function gives back.
- `return` hands the value to the caller and ends the function.
- A function that returns nothing uses `void`.

## Arrow syntax

A function whose body is a single expression can use `=>`:

```dart
int square(int n) => n * n;
String greet(String name) => 'Hello, $name!';
```

## Why functions matter

- **Reuse:** write the logic once, call it many times.
- **Names:** `getFirstWord(text)` explains itself better than five loose lines.
- **Testing:** a small function with clear inputs and outputs is easy to
  check — the exercises in this course do exactly that.

## Parameters recap

```dart
double average(double a, double b) {
  return (a + b) / 2;
}

average(10, 20); // 15.0
```

The values you pass (`10`, `20`) are called **arguments**; the names in
the definition (`a`, `b`) are **parameters**.

## Key points

- Declare the return type; use `void` when nothing is returned.
- `return` exits the function immediately with a value.
- Single-expression functions can use the arrow form `=>`.
