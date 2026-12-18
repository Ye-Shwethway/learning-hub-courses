# Generic Extensions & Static Dispatch

Extensions can also be generic, attaching utilities to any `List<T>` or `Iterable<T>`:

```dart
extension SafeList<T> on List<T> {
  T? get firstOrNull => isEmpty ? null : first;
}
```

## Important Caveat: Static Types Only

Extension methods are resolved **statically** based on the variable's declared type, not its runtime type. Calling an extension method on a `dynamic` variable throws a `NoSuchMethodError` at runtime!
