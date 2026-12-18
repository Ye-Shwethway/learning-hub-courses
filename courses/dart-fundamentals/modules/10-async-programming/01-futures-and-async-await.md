# Futures & `async` / `await`

Dart runs your code on a single thread (an **isolate**) coordinated by an
**event loop** (a microtask queue and an event queue). Slow work like reading
files or calling an HTTP API uses **concurrency** instead of blocking the
thread: it returns a **`Future<T>`** — a promise of a value (or error) that
will arrive later.

## Using `async` and `await`

Mark a function `async` to use `await` inside it. `await` pauses that function
until the `Future` completes, letting the event loop handle other work in the
meantime, and then resumes with the unwrapped value:

```dart
Future<String> fetchGreeting() async {
  await Future<void>.delayed(const Duration(milliseconds: 10));
  return 'Hello from the future!';
}
```

Any `async` function automatically wraps its returned value in a `Future`. You
can also create an already-completed future with `Future.value(42)`.

## Key points

- Dart handles async I/O concurrently on a single isolate via the event loop.
- `Future<T>` represents a single asynchronous result (value or error).
- `await` unwraps a `Future<T>` inside an `async` function without blocking the thread.
