# Microtask Queue vs Event Queue Ordering

Dart's event loop actually manages **two** queues:

1. **Microtask queue** (`Future.microtask(...)`, `scheduleMicrotask(...)`, `Future.value(...).then(...)`): high-priority internal tasks that run immediately after synchronous code finishes and **before** any event-queue callback.
2. **Event queue** (`Future(...)`, `Future.delayed(...)`, timers, I/O): regular asynchronous events processed in FIFO order once the microtask queue is empty.

```dart
void main() {
  print('1 sync');
  Future(() => print('3 event'));
  Future.microtask(() => print('2 microtask'));
}
// Output:
// 1 sync
// 2 microtask
// 3 event
```

Avoid flooding the microtask queue with recursive work — it can starve the event queue and freeze UI rendering.
