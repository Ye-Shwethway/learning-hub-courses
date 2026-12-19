# Async Error Handling & `Future.wait`

## Catching Async Errors With `try` / `catch`

When an awaited `Future` completes with an error (for example a failed network call), `await` rethrows that error right at the `await` line — so normal `try / catch` catches it cleanly:

```dart
Future<String> readOrFallback(Future<String> task, String fallback) async {
  try {
    return await task;
  } catch (_) {
    return fallback;
  }
}
```

### Trace

1. If `task` completes with `'ok'`, `await task` returns `'ok'` and `catch` is skipped.
2. If `task` completes with an exception, control jumps straight into `catch (_)` and returns `fallback`.

> **Watch out:** Inside `try`, you must write `return await task;` (not bare `return task;`). Without `await`, the function returns the `Future` immediately and exits the `try` block *before* the error ever fires, so `catch` will never run!

<!-- page -->

## Running Futures Together With `Future.wait` and the Event Loop

Dart runs async `Future` tasks **concurrently on a single thread** using an **event loop** (microtask queue + event queue). When you have a `List<Future<int>>`, `await Future.wait(tasks)` waits for all of them in parallel and returns a `List<int>` of their results in order:

```dart
Future<int> sumAll(List<Future<int>> tasks) async {
  final results = await Future.wait(tasks);
  var sum = 0;
  for (final n in results) {
    sum += n;
  }
  return sum;
}
```

### Trace

1. `Future.wait([Future.value(2), Future.value(5)])` resolves to `[2, 5]`.
2. The `for-in` loop adds `2 + 5` and returns `7`.

<!-- page -->

## Key Points

- Use `try { return await task; } catch (_) { ... }` to catch async errors safely.
- `await Future.wait(tasks)` awaits a list of futures concurrently and returns their results as a `List`.
- Dart schedules futures concurrently on a single main isolate using an event loop.
