# Single-Threaded Dart & the Event Loop

Dart code inside an isolate runs on a **single thread** powered by an **event loop**. Instead of blocking the thread while waiting for disk I/O, timers, or network responses, Dart registers callbacks and continues processing other work.

## Synchronous Code Always Finishes First

Every synchronous statement in the currently executing function runs to completion before the event loop picks up the next queued task:

```dart
void main() {
  print('1');
  Future(() => print('2'));
  print('3');
}
// Output:
// 1
// 3
// 2
```

Because `Future(() => ...)` schedules its callback onto the **event queue**, `'3'` always prints before `'2'`.
