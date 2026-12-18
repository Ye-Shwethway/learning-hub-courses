# Coding Interfaces with `implements`

An **interface** defines *what* an object can do without committing to *how* it does it. In Dart, there is no separate `interface` keyword required to create one — every class implicitly defines an interface, and `abstract class` (or `abstract interface class` in Dart 3) is the standard way to declare a pure contract.

Use `implements` to fulfill an interface:

```dart
abstract class DataRepository {
  double? fetchTemperature(String city);
}

class FakeWebServer implements DataRepository {
  @override
  double? fetchTemperature(String city) => 22.5;
}
```

## Factory Constructor Pattern

You can even attach a `factory` constructor to an abstract interface so callers can write `DataRepository()` without naming the concrete class:

```dart
abstract class DataRepository {
  factory DataRepository() => FakeWebServer();
  double? fetchTemperature(String city);
}
```
