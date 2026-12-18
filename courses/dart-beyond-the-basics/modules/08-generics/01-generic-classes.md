# Creating Generic Classes

You have already used generic collections like `List<String>` and `Map<String, int>`. Generics let **your own classes** work with any type while preserving full compile-time type safety (no `Object` downcasting or `dynamic` loopholes).

```dart
class Node<T> {
  Node(this.value, {this.left, this.right});
  final T value;
  Node<T>? left;
  Node<T>? right;
}

final intTree = Node<int>(7, left: Node(1), right: Node(9));
final strTree = Node<String>('root');
```

Conventional single-letter type parameter names:
- `T` for a general type
- `E` for an element of a collection (e.g. `Stack<E>`)
- `K`, `V` for map keys and values
