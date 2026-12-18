# Overriding Methods & Multi-Level Hierarchies

A subclass can replace an inherited method or getter using the `@override` annotation. Inside the override, you can still invoke the parent's implementation with `super.methodName()`.

```dart
class Vehicle {
  String describe() => 'A general vehicle';
}

class Car extends Vehicle {
  @override
  String describe() => '${super.describe()} with four wheels';
}

class ElectricCar extends Car {
  @override
  String describe() => '${super.describe()} powered by a battery';
}
```

`@override` tells the Dart analyzer to warn you immediately if you mistype the method name or signature.
