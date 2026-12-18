# Callback Functions, Typedefs & Tear-Offs

Callbacks let a class or utility notify callers when work finishes or an event occurs, without knowing the caller's concrete type.

## Typing Callbacks & `typedef`

Always give callback parameters explicit function types instead of bare `Function`:

```dart
typedef IntTransform = int Function(int value);

List<int> applyAll(List<int> items, IntTransform transform) {
  return [for (final x in items) transform(x)];
}
```

## Tear-Offs

When an existing function or method already matches the expected callback signature, pass its name directly without wrapping it in a lambda:

```dart
final words = ['dart', 'rocks'];
words.forEach(print); // tear-off instead of (w) => print(w)
```
