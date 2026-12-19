# Futures & `async` / `await`

Reading a file, calling an API, or waiting for a timer takes time. Instead of freezing the whole app while waiting, Dart returns a **`Future<T>`** — a promise box that starts **uncompleted** and later completes with either a value of type `T` or an error.

## Narrated Walkthrough of a Complete Async Program

Read this tiny program and watch the exact order lines print:

```dart
Future<String> fetchGreeting() async {
  print('2. Inside fetchGreeting (before await)');
  await Future.delayed(Duration(milliseconds: 10));
  print('4. Inside fetchGreeting (after await)');
  return 'hello';
}

void main() async {
  print('1. Starting main');
  final future = fetchGreeting();
  print('3. Back in main while Future is pending');
  final text = await future;
  print('5. Got result: ${text.toUpperCase()}');
}
```

### Step-by-Step Trace

1. `main()` starts synchronously and prints **`1. Starting main`**.
2. `fetchGreeting()` runs synchronously *up to its first `await`*, printing **`2. Inside fetchGreeting (before await)`**.
3. At `await Future.delayed(...)`, `fetchGreeting()` **pauses** and immediately hands an uncompleted `Future<String>` back to `main()`.
4. `main()` keeps running synchronously and prints **`3. Back in main while Future is pending`**.
5. Now `main()` hits `await future;` and pauses until the timer finishes.
6. 10 ms later, the event loop resumes `fetchGreeting()`, which prints **`4. Inside fetchGreeting (after await)`** and completes the `Future` with `'hello'`.
7. `main()` resumes with `text = 'hello'` and prints **`5. Got result: HELLO`**.

<!-- page -->

## Writing `async` Functions That Return `Future<T>`

Any function that uses `await` must be marked `async` and declare a `Future<T>` return type. Inside an `async` function, you can `await` one or several futures and work with their unwrapped values normally:

```dart
Future<int> sumFutures(Future<int> a, Future<int> b) async {
  final first = await a;
  final second = await b;
  return first + second;
}
```

### Trace

1. `await a` unwraps `Future<int>` into a plain `int` (`first`).
2. `await b` unwraps the second `Future<int>` into `second`.
3. `return first + second;` automatically wraps the `int` sum into the returned `Future<int>`.

> **Watch out:** Forgetting `await` on a `Future<String>` gives you the `Future` box itself (`Instance of 'Future<String>'`), not the `String` inside — so calling `.toUpperCase()` on it won't even compile!

<!-- page -->

## Key Points

- A `Future<T>` represents a value of type `T` that will arrive later.
- Mark functions that use `await` with `async` and return `Future<T>`.
- `await` pauses only the current `async` function until the `Future` completes, then hands back the unwrapped value.
