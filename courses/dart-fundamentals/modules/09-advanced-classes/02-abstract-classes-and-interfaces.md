# Abstract Classes & Interfaces

When you want to define a shared contract without allowing callers to
instantiate a half-baked base type, use **`abstract class`** and
**`implements`**.

## Abstract classes

An `abstract class` cannot be instantiated directly (`Shape()` is a compile
error). It can declare **abstract methods** (signatures with no body) that
subclasses *must* implement, alongside concrete helper methods:

```dart
abstract class Shape {
  double area();
}

class Square extends Shape {
  const Square(this.side);
  final double side;

  @override
  double area() => side * side;
}
```

## Implicit interfaces & `implements`

In Dart, **every class defines an implicit interface** containing all of its
public members. A class can `implements` one or more interfaces — unlike
`extends`, it inherits **no implementation** and must provide its own bodies
for every member:

```dart
abstract class DataStore {
  String read(String key);
}

class MemoryStore implements DataStore {
  @override
  String read(String key) => 'value:$key';
}
```

This separation lets business logic depend on an abstract interface (`DataStore`)
while tests swap in an in-memory fake.

## Key points

- `abstract class` cannot be instantiated directly and can declare body-less contract methods.
- `extends` inherits implementation (single parent); `implements` enforces a contract (multiple interfaces allowed).
- Programming against abstract interfaces decouples core logic from storage or network details.
