# Streams

While a `Future<T>` delivers **one** asynchronous value, a **`Stream<T>`**
delivers a **sequence of values over time** — like chunks of a file, WebSocket
messages, or keyboard events.

## Consuming a stream with `await for`

Inside an `async` function, `await for` processes each event as it arrives and
finishes cleanly when the stream closes:

```dart
Future<int> sumStream(Stream<int> numbers) async {
  var total = 0;
  await for (final n in numbers) {
    total += n;
  }
  return total;
}
```

## Creating and transforming streams

- Create a quick stream from a list with `Stream.fromIterable([1, 2, 3])`.
- Transform streams with familiar methods like `.where(...)` and `.map(...)`.
- Generate a custom stream lazily with an **`async*`** generator function and
  `yield`:

```dart
Stream<int> countUp(int max) async* {
  for (var i = 1; i <= max; i++) {
    yield i;
  }
}
```

## Key points

- `Future<T>` = one async value; `Stream<T>` = zero or more async values over time.
- Use `await for (final item in stream)` to consume a stream sequentially in an `async` function.
- Streams support `.where`, `.map`, and custom `async*` / `yield` generators.
