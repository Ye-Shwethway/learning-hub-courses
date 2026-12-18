# Creating Futures From Scratch with `Completer`

Usually `async` functions or `Future.delayed` / `Future.value` are all you need. When bridging a callback-based API into a `Future`, use `Completer<T>` from `dart:async`:

```dart
import 'dart:async';

Future<String> delayedGreeting(String name) {
  final completer = Completer<String>();
  Timer(const Duration(milliseconds: 10), () {
    if (name.isEmpty) {
      completer.completeError(ArgumentError('Name cannot be empty'));
    } else {
      completer.complete('Hello, $name!');
    }
  });
  return completer.future;
}
```

A `Completer` can only be completed **once** — calling `complete` a second time throws a `StateError`.
