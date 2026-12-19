# Abstract Classes & Interfaces

An **`abstract class`** defines a shared contract that cannot be instantiated directly (`Shape()` is a compile error). It can declare **abstract methods** (signatures with `;` and no body) that every concrete subclass must implement:

```dart
abstract class Shape {
  const Shape();
  double area();
}

class Triangle extends Shape {
  const Triangle(this.base, this.height);
  final double base;
  final double height;

  @override
  double area() => 0.5 * base * height;
}
```

### Trace

1. `const t = Triangle(6, 4);` creates a concrete `Shape` with `base = 6`, `height = 4`.
2. `t.area()` runs `0.5 * 6 * 4` -> returns `12.0`.

<!-- page -->

## `extends` vs `implements`

Every class in Dart implicitly defines an **interface**.
- **`extends`** inherits real method bodies from **one** superclass.
- **`implements`** promises to provide **every** method and field of one or more types, inheriting **no** bodies — ideal for test doubles like `FakeClock`:

```dart
abstract class Clock {
  int currentYear();
}

class FakeClock implements Clock {
  @override
  int currentYear() => 2026;
}
```

### Trace

1. `FakeClock` adopts `Clock`'s contract and supplies `currentYear() => 2026`.
2. Any code expecting a `Clock` can call `clock.currentYear()` and get deterministic `2026`.

> **Watch out:** When you use `implements`, you must override *every* public member of the target class — even ones that already had bodies in the original class.

<!-- page -->

## Key Points

- `abstract class` defines a contract (with optional abstract methods) that cannot be instantiated directly.
- `extends` inherits implementation from one class; `implements` adopts one or more interface contracts without inheriting bodies.
