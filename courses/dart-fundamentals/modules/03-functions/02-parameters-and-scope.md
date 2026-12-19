# Optional, Named & Default Parameters

Positional parameters (`add(3, 5)`) work well when there are only one or two inputs. When a function has options or flags, **named parameters** wrapped in `{...}` make call sites self-documenting.

## Named Parameters With Default Values

Any named parameter with a default value (`= 'Hello'`) is optional at the call site:

```dart
String greetUser(String name, {String greeting = 'Hello'}) {
  return '$greeting, $name!';
}

void main() {
  print(greetUser('Su'));
  print(greetUser('Su', greeting: 'Welcome'));
}
```

### Trace

1. `greetUser('Su')` omits `greeting`, so Dart uses the default `'Hello'` -> prints `Hello, Su!`.
2. `greetUser('Su', greeting: 'Welcome')` overrides `greeting` -> prints `Welcome, Su!`.

<!-- page -->

## Making a Named Parameter `required`

If a named parameter has **no** default value and cannot be null, mark it with `required` so callers cannot forget it:

```dart
double applyDiscount(double price, {required double percent}) {
  return price * (1 - percent / 100);
}

void main() {
  print(applyDiscount(100.0, percent: 20));
}
```

### Trace

1. `price = 100.0`, `percent = 20`.
2. `1 - 20 / 100` evaluates to `0.8`.
3. `100.0 * 0.8` returns `80.0` and prints `80.0`.

> **Watch out:** Forgetting `required` on a non-nullable named parameter with no default value is a compile error under Dart null safety. Also, variables declared inside a function live only inside that function's **scope** (`{ ... }`) and cannot be read outside it.

<!-- page -->

## Key Points

- Wrap named parameters in `{...}` and pass them by name (`percent: 20`).
- Give optional named parameters a default value (`= ...`) or mark mandatory ones `required`.
- Variables exist only inside the `{ ... }` scope where they are declared.
