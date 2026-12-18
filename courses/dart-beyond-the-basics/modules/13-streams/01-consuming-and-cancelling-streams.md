# Listening, Cancelling & Broadcast Streams

A `Future<T>` delivers a single value; a `Stream<T>` delivers **zero or more** values over time.

## Single-Subscription vs Broadcast Streams

- **Single-subscription streams** (the default) allow only one listener.
- **Broadcast streams** (`stream.asBroadcastStream()` or `StreamController.broadcast()`) allow multiple listeners simultaneously.

## Cancelling a Subscription

Calling `stream.listen(...)` returns a `StreamSubscription<T>`. Always cancel subscriptions you no longer need (`await subscription.cancel()`) to prevent memory leaks:

```dart
final sub = stream.listen((value) {
  print(value);
});
await sub.cancel();
```
