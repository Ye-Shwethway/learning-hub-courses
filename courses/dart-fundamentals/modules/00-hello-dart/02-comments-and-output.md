# Comments & Console Output

Comments are notes written for humans that the Dart compiler completely ignores. They help explain *why* a piece of code exists or let you temporarily silence a line while testing.

## Single-Line Comments (`//`)

Anything from `//` to the end of that line is ignored by Dart.

```dart
void main() {
  // print('This line will NOT run');
  print('System online');
}
```

### Trace

1. Line 2 starts with `//`, so Dart skips it completely.
2. Line 3 runs and prints `System online`.

<!-- page -->

## Block Comments (`/* ... */`) and Doc Comments (`///`)

- Use `/* ... */` to comment out multiple lines at once.
- Use `///` directly above a function or class to write **documentation comments** that Dart's doc tools can turn into API pages.

```dart
/// Prints a short status greeting.
void main() {
  /*
    These lines are ignored
    across multiple lines.
  */
  print('Ready');
}
```

### Trace

1. The `///` line documents `main` without changing runtime behaviour.
2. The `/* ... */` block is skipped.
3. Only `Ready` is printed.

> **Watch out:** Commenting out a closing brace `}` inside `/* ... */` or `//` will break the surrounding function with a syntax error — always check that your braces still match.

<!-- page -->

## Key Points

- `//` comments out the rest of a single line.
- `/* ... */` comments out a block spanning multiple lines.
- `///` writes Dart API documentation comments.
