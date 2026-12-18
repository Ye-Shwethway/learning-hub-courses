# Defining Abstract Classes & Methods

Some concepts — like `Animal` or `Shape` — exist to define a shared contract and shared behavior, but it makes no sense to instantiate a generic `Shape()` directly.

Marking a class `abstract` prevents direct instantiation and allows **abstract methods** (method signatures with no body):

```dart
abstract class Animal {
  bool isAlive = true;

  void eat();   // abstract — subclasses MUST implement
  void move();  // abstract — subclasses MUST implement

  @override
  String toString() => 'I am a $runtimeType';
}
```

Any concrete (non-abstract) subclass that `extends Animal` is required by the compiler to implement both `eat()` and `move()`.
