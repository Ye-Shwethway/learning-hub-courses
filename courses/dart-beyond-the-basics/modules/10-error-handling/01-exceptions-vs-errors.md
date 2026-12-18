# Exceptions vs Errors & `try-catch-finally`

Dart separates runtime problems into two families:

- **`Exception`** (recoverable): expected failure conditions such as invalid user input (`FormatException`), missing files, or network timeouts. You should catch and handle these gracefully.
- **`Error`** (programmer bug): contract violations such as `RangeError`, `StateError`, or `ArgumentError`. Fix the bug in code rather than swallowing `Error` silently.

## `try`, `catch`, and `finally`

```dart
try {
  final value = int.parse('not-a-number');
  print(value);
} catch (e, stackTrace) {
  print('Parsing failed: $e');
} finally {
  print('Always runs, success or failure.');
}
```

Code inside `finally` executes whether the `try` block succeeded, threw, or returned early — ideal for closing files or releasing resources.
