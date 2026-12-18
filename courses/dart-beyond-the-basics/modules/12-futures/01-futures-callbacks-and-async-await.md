# Futures, Callbacks & `async`/`await` in Depth

In *Dart Fundamentals*, you met basic `Future` and `async`/`await`. Here we go deeper into how a `Future<T>` transitions between states:

1. **Uncompleted**: the async operation is still running.
2. **Completed with a value**: yields a `T`.
3. **Completed with an error**: carries an error object and stack trace.

## Callbacks vs `async`/`await`

You can attach callbacks directly:

```dart
fetchUser()
    .then((user) => print(user))
    .catchError((e) => print('Failed: $e'))
    .whenComplete(() => print('Done'));
```

Or express the same flow sequentially with `async`/`await` and `try`/`catch`/`finally`, which reads far more cleanly when chaining multiple async steps.
