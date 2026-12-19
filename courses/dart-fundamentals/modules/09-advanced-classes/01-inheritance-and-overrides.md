# Inheritance & Method Overriding

Use **`extends`** to create a subclass that inherits all fields and methods from one superclass. Dart's **super parameters** (`super.brand`) forward constructor arguments cleanly to the parent constructor:

```dart
class Vehicle {
  const Vehicle(this.brand);
  final String brand;
  String fuelType() => 'gasoline';
}

class ElectricCar extends Vehicle {
  const ElectricCar(super.brand);

  @override
  String fuelType() => 'electric';
}
```

### Trace

1. `const ev = ElectricCar('Volt');` passes `'Volt'` up to `Vehicle(this.brand)`, setting `ev.brand = 'Volt'`.
2. `ev.fuelType()` calls the overridden method and returns `'electric'` instead of `'gasoline'`.

<!-- page -->

## Extending Parent Behaviour With `super.method()`

Instead of replacing a parent method completely, you can call `super.method()` inside your override to build on top of it:

```dart
class Member {
  const Member(this.name);
  final String name;
  String badge() => name;
}

class VipMember extends Member {
  const VipMember(super.name);

  @override
  String badge() => 'VIP: ${super.badge()}';
}
```

### Trace

1. `const m = VipMember('Su');` stores `name = 'Su'`.
2. `m.badge()` calls `super.badge()` (`'Su'`) and prepends `'VIP: '` -> returns `'VIP: Su'`.

> **Watch out:** Always annotate overridden methods with `@override` — if you accidentally misspell the method name, Dart warns you immediately instead of silently creating a brand-new unrelated method.

<!-- page -->

## Key Points

- `class Sub extends Super` inherits fields and methods from one parent class.
- Use `super.field` in subclass constructors to forward arguments to the parent.
- Use `@override` and `super.method()` to customise or extend inherited behaviour.
