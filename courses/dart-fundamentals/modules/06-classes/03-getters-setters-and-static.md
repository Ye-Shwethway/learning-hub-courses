# Getters, Setters & Static Members

## Computed Properties With `get`

A **getter** (`Type get name => ...`) computes a value on demand while looking like a normal field to callers:

```dart
class Circle {
  const Circle(this.radius);
  final double radius;

  double get circumference => 2 * 3.14 * radius;
  bool get isLarge => radius >= 10;
}

void main() {
  const c = Circle(10);
  print(c.circumference);
  print(c.isLarge);
}
```

### Trace

1. `c.circumference` computes `2 * 3.14 * 10 = 62.8` -> prints `62.8`.
2. `c.isLarge` evaluates `10 >= 10` -> prints `true`.

<!-- page -->

## Library Privacy (`_`) and `static` Members

- Prefixing a field or method with `_` (like `_secret`) makes it **private to the Dart library (file)** where it is declared — not just the class block!
- **`static`** fields and methods belong to the **class itself**, shared across all instances (`Ticket.created`, `Ticket.reset()`):

```dart
class Ticket {
  Ticket(this.label) {
    created++;
  }

  final String label;
  static int created = 0;

  static void reset() {
    created = 0;
  }
}
```

### Trace

1. `Ticket('A')` increments `Ticket.created` from `0` to `1`.
2. `Ticket('B')` increments `Ticket.created` from `1` to `2`.
3. `Ticket.reset()` resets `Ticket.created` back to `0`.

> **Watch out:** Inside a `static` method you cannot refer to instance fields like `label` because a `static` method is called on the class (`Ticket.reset()`), not on a specific instance.

<!-- page -->

## Key Points

- Use `get` for computed read-only properties (`c.circumference`).
- A leading `_` makes a member private to its Dart file (library).
- `static` fields and methods are shared on the class itself, not per instance.
