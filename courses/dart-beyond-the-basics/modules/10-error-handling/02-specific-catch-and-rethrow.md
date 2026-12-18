# Catching Specific Types & `rethrow`

Use `on SomeType` clauses to handle each exception type specifically, ordered from most specific to most general:

```dart
try {
  process(input);
} on FormatException catch (e) {
  print('Bad format: ${e.message}');
} on UnsupportedError {
  print('Operation not supported');
}
```

## Preserving Stack Traces with `rethrow`

If you need to log or clean up when an exception occurs and then let the caller handle it, use `rethrow;` instead of `throw e;`. `rethrow` preserves the original stack trace!
