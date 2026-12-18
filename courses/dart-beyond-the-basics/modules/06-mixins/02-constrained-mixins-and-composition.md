# Constrained Mixins with `on` & Linearization

Sometimes a mixin needs to call a member that belongs to a specific base class. Use `on` to restrict which classes may apply the mixin:

```dart
abstract class Animal {
  String get name;
}

mixin Greeter on Animal {
  String greet() => 'Hello from $name!';
}

class Parrot extends Animal with Greeter {
  @override
  final String name = 'Polly';
}
```

## Mixin Order Matters

When a class applies multiple mixins (`with A, B`), if both define the same method name, the **rightmost** mixin (`B`) wins.
