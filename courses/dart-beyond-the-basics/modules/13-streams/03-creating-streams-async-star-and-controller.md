# Creating Streams with `async*` & `StreamController`

Dart offers two primary ways to build your own streams from scratch:

## 1. Asynchronous Generator (`async*` + `yield`)

```dart
Stream<int> countdown(int from) async* {
  for (var i = from; i >= 1; i--) {
    yield i;
  }
}
```

Use `yield* otherStream;` to forward all events from another stream.

## 2. `StreamController<T>`

When events arrive from imperative callbacks or external sources, push values into `controller.sink.add(value)` and expose `controller.stream`. Always call `controller.close()` when no more events will arrive.
