# Getters, Setters & Static Members

Encapsulation keeps an object's internal state valid while exposing a clean
public surface.

## Library privacy (`_`) and getters / setters

In Dart, prefixing an identifier with an underscore (`_balance`) makes it
**library-private** (accessible only inside the same `.dart` file). Expose
computed or guarded access with `get` and `set`:

```dart
class BankAccount {
  double _balance = 0;

  double get balance => _balance;

  set deposit(double amount) {
    if (amount > 0) _balance += amount;
  }
}
```

## `static` fields and methods

A `static` member belongs to the **class itself**, not to individual objects.
Access it through the class name (`MathHelper.pi`, `Counter.totalCreated`):

```dart
class AppConfig {
  static const String appName = 'Learning Hub';
  static String banner() => '=== $appName ===';
}
```

## Key points

- Prefixing a field with `_` makes it private to its Dart library.
- `get` exposes a read-only or computed property; `set` lets you validate writes.
- `static` members are shared across the entire class and accessed via `ClassName.member`.
