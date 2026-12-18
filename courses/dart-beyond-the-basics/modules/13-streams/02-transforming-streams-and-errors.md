# Transforming Streams & Stream Error Handling

Like `Iterable`, `Stream` supports functional operators that produce new transformed streams:

- `where((e) => ...)` filters events.
- `map((e) => ...)` transforms each event synchronously.
- `asyncMap((e) async => ...)` transforms each event asynchronously in order.
- `handleError((e) => ...)` intercepts errors emitted on the stream without necessarily terminating it.

```dart
final doubledEvens = numbers
    .where((n) => n.isEven)
    .map((n) => n * 2);
```
