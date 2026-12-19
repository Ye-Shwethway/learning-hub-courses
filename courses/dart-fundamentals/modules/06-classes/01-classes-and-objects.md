# Classes, Objects & Methods

A **`class`** is a blueprint bundling **fields** (data) and **methods** (behaviour) into one custom type. Creating an instance from a class produces an **object**:

```dart
class Rectangle {
  double width = 0;
  double height = 0;

  double area() => width * height;
}

void main() {
  var r = Rectangle();
  r.width = 4;
  r.height = 3;
  print(r.area());
}
```

### Trace

1. `Rectangle()` allocates a new object with `width = 0` and `height = 0`.
2. Setting `r.width = 4` and `r.height = 3` updates its fields.
3. `r.area()` computes `4 * 3 = 12.0` -> prints `12.0`.

<!-- page -->

## Cascade Notation (`..`) and `toString()`

The **cascade operator `..`** lets you set multiple fields or call several methods on the same object without repeating its name. Overriding `toString()` controls how `print(obj)` displays your object:

```dart
class Point {
  int x = 0;
  int y = 0;

  @override
  String toString() => '($x, $y)';
}

void main() {
  var p = Point()
    ..x = 3
    ..y = 7;
  print(p);
}
```

### Trace

1. `Point()` creates a new point at `(0, 0)`.
2. `..x = 3` sets `x` to `3` and returns the same `Point` object.
3. `..y = 7` sets `y` to `7` and returns that same `Point`.
4. `print(p)` calls `p.toString()` -> prints `(3, 7)`.

> **Watch out:** Without overriding `toString()`, `print(p)` prints `Instance of 'Point'` instead of `(3, 7)`.

<!-- page -->

## Key Points

- A `class` bundles fields and methods into a reusable custom type.
- Use cascade notation (`..`) to configure several members on the same object cleanly.
- Override `toString()` for readable `print(obj)` output.
