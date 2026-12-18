# Sharing Behavior Across Unrelated Classes with Mixins

Suppose `Robin` extends `Bird`, `Platypus` extends `Animal`, and `Snake` extends `Reptile`. Both `Robin` and `Platypus` lay eggs, yet they do not share a single immediate superclass that excludes `Dog` or `Cat`.

- `extends` only allows one parent.
- `implements` forces you to re-write the method body in every class.

A **mixin** lets you bundle reusable methods and fields and attach them to any class with the `with` keyword:

```dart
mixin EggLayer {
  String layEggs() => 'Plop plop';
}

mixin Flyer {
  String fly() => 'Swoosh swoosh';
}

class Robin extends Bird with EggLayer, Flyer {}
class Platypus extends Animal with EggLayer {}
```

Mixins cannot declare generative constructors, which keeps them composable across unrelated hierarchies.
