# Inheritance & Method Overriding

**Inheritance** lets a subclass reuse fields and methods from a parent
(**superclass**) using `extends`, and specialize behavior with `@override`.

## `extends`, `super`, and `@override`

```dart
class Animal {
  const Animal(this.name);
  final String name;

  String speak() => '...';
}

class Dog extends Animal {
  const Dog(super.name);

  @override
  String speak() => '$name says woof!';
}
```

Dart supports **single inheritance**: a class can extend only one superclass
(every class implicitly inherits from `Object`). You can forward constructor
arguments cleanly with `super.field` and call the parent's version of a method
via `super.method()`.

## Polymorphism

Because `Dog` is an `Animal`, a `List<Animal>` can hold different subclasses,
and calling `animal.speak()` dispatches to each object's overridden version at
run time.

## Key points

- Use `extends` to share implementation from one parent class.
- Annotate overridden members with `@override` so the compiler verifies the signature.
- Forward parent constructor parameters concisely with `super.param`.
