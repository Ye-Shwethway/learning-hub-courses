# Streams

A `Future<T>` delivers **one** value asynchronously. A **`Stream<T>`** delivers a **sequence** of zero or more values over time (like keystrokes, sensor ticks, or file chunks).

## Consuming a Stream With `await for`

Inside an `async` function, `await for (final item in stream)` waits for each event as it arrives and stops cleanly when the stream closes:

```dart
Future<int> sumPositiveStream(Stream<int> numbers) async {
  var total = 0;
  await for (final n in numbers) {
    if (n > 0) total += n;
  }
  return total;
}
```

### Trace

1. Suppose `numbers` emits `3`, `-2`, `5`, then closes.
2. `n = 3` (`> 0` -> `total = 3`).
3. `n = -2` (not `> 0` -> skipped).
4. `n = 5` (`> 0` -> `total = 8`).
5. Stream closes -> loop ends and returns `8`.

<!-- page -->

## Creating a Stream With `async*` and `yield`

Mark a function `async*` to write a **stream generator**, and use **`yield value;`** to emit each item onto the stream without ending the function:

```dart
Stream<int> evenUpTo(int max) async* {
  for (var i = 2; i <= max; i += 2) {
    yield i;
  }
}
```

### Trace

1. `evenUpTo(6)` enters the loop with `i = 2` -> yields `2`.
2. Next step `i = 4` -> yields `4`.
3. Next step `i = 6` -> yields `6`.
4. `i = 8 > 6` -> loop ends and the stream closes cleanly.

> **Watch out:** Use `async*` (with the asterisk) + `yield` for `Stream` generators, and `async` (no asterisk) + `return` for `Future` functions. Mixing them up is a compile error.

<!-- page -->

## Key Points

- `Stream<T>` delivers multiple asynchronous values over time.
- Consume a stream inside an `async` function with `await for (final x in stream)`.
- Produce a stream using an `async*` generator function and `yield`.
