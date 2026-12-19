# Initializer Lists & Factory Constructors

Sometimes a constructor needs to compute a derived `final` field, validate inputs, or parse data from a `Map` before returning an instance. Dart gives you two clean tools for this: **initializer lists** and **`factory` constructors**.

## Initializer Lists (`: field = expr`)

An initializer list runs **before** the constructor body, which is the only place you can assign computed values to `final` fields or run `assert(...)` checks:

```dart
class Box {
  Box(this.width, this.height)
      : assert(width > 0 && height > 0),
        area = width * height;

  final double width;
  final double height;
  final double area;
}
```

### Trace

1. `Box(4, 5)` sets `width = 4` and `height = 5`.
2. `assert(4 > 0 && 5 > 0)` succeeds.
3. `area` is computed as `20.0` and locked as `final` before the object is returned.

<!-- page -->

## `factory` Constructors

A **`factory` constructor** does not have to allocate a brand-new object blindly — it can run arbitrary Dart logic (such as reading keys out of a `Map` and casting them with `as`) and `return` an instance:

```dart
class Item {
  const Item({required this.name, required this.price});

  factory Item.fromMap(Map<String, Object> map) {
    return Item(
      name: map['name'] as String,
      price: map['price'] as int,
    );
  }

  final String name;
  final int price;
}

void main() {
  final item = Item.fromMap({'name': 'Pen', 'price': 2});
  print('${item.name}: ${item.price}');
}
```

### Trace

1. `Item.fromMap(...)` extracts `map['name']` as `'Pen'` (`String`) and `map['price']` as `2` (`int`).
2. It calls `Item(name: 'Pen', price: 2)` and returns that instance.
3. `print(...)` outputs `Pen: 2`.

> **Watch out:** Inside a `factory` constructor you cannot access `this` because no instance exists yet — you must explicitly `return` an instance!

<!-- page -->

## Key Points

- Initializer lists (`: field = expr`) run before the constructor body and can compute `final` fields or check `assert(...)`.
- `factory` constructors run custom logic (like parsing a `Map`) and explicitly `return` an instance.
