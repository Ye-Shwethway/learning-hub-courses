# Closures & Lexical Scope

A **closure** is a function object that retains access to variables from its enclosing lexical scope even after that enclosing function has returned.

```dart
int Function() makeCounter({int start = 0}) {
  var count = start;
  return () {
    count++;
    return count;
  };
}

final counterA = makeCounter();
print(counterA()); // 1
print(counterA()); // 2

final counterB = makeCounter(start: 10);
print(counterB()); // 11 (independent captured state)
```

Each call to `makeCounter` creates a fresh `count` variable captured privately by the returned closure.
