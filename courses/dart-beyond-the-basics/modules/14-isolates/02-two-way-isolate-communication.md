# Two-Way Isolate Communication with `SendPort` & `ReceivePort`

When a long-lived worker isolate needs to receive multiple requests and send back replies, both sides create a `ReceivePort`:

1. Main isolate creates `mainReceivePort` and spawns the worker with `mainReceivePort.sendPort`.
2. Worker creates `workerReceivePort` and sends `workerReceivePort.sendPort` back as its **first message** (the handshake).
3. Main isolate uses that `workerSendPort` to send requests; the worker processes each request and sends replies back on `mainSendPort`.
4. When finished, close the `ReceivePort`s (or kill the isolate) so the Dart VM exits cleanly.

```dart
void workerEntry(SendPort mainSendPort) {
  final workerPort = ReceivePort();
  mainSendPort.send(workerPort.sendPort);
  workerPort.listen((message) {
    if (message == 'stop') {
      workerPort.close();
    } else if (message is int) {
      mainSendPort.send(message * 2);
    }
  });
}
```
