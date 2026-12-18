# Async Error Handling & `Future.wait`

Network calls and disk operations can fail. With `async` / `await`, you handle
asynchronous errors using the same `try / catch / finally` blocks you already
know from synchronous code.

## `try / catch / finally` with `await`

```dart
Future<String> safeRead(Future<String> task) async {
  try {
    return await task;
  } catch (_) {
    return 'fallback';
  } finally {
    // Runs whether task succeeded or threw
  }
}
```

## Running multiple futures concurrently with `Future.wait`

If two independent `Future`s do not depend on each other, awaiting them one by
one waits for both durations sequentially. Pass them to `Future.wait([...])` to
run them concurrently and receive a `List` of results in order:

```dart
final results = await Future.wait([fetchA(), fetchB()]);
```

## Key points

- Wrap `await` calls in `try / catch / finally` to recover gracefully from failed futures.
- Use `Future.wait([...])` to await multiple independent futures concurrently.
- Always handle errors on futures — an unhandled async error crashes the program.
