# Offloading CPU Work with `Isolate.run` & One-Way Ports

Async I/O (`Future` / `Stream`) keeps the main isolate responsive while waiting on external systems, but **CPU-heavy computation** (parsing huge JSON, image processing, heavy math) still blocks the single event loop.

To run Dart code in parallel on another CPU core, spawn a separate **Isolate**. Unlike OS threads in C++ or Java, Dart isolates do **not** share mutable memory — they communicate exclusively by passing messages, which eliminates data races by design.

## The Simplest Way: `Isolate.run`

For one-shot background computations, `Isolate.run` spawns an isolate, executes the closure, returns the result as a `Future`, and shuts the isolate down automatically:

```dart
import 'dart:isolate';

Future<int> computeSum(int limit) {
  return Isolate.run(() {
    var sum = 0;
    for (var i = 1; i <= limit; i++) {
      sum += i;
    }
    return sum;
  });
}
```

## One-Way `Isolate.spawn` with `ReceivePort` / `SendPort`

For more control, create a `ReceivePort` on the main isolate, pass its `sendPort` into `Isolate.spawn`, and listen for messages coming back. Always close the `ReceivePort` when done so the program can exit cleanly.
