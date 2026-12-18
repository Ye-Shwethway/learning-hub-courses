# Creating Subclasses & Forwarding to `super`

Inheritance lets a specialized class reuse fields and methods from a more general parent class via `extends`. Every class in Dart ultimately extends `Object`.

## Super Parameters

Modern Dart supports concise `super.field` parameters that forward arguments directly to the superclass constructor:

```dart
class Person {
  Person(this.givenName, this.surname);
  final String givenName;
  final String surname;
  String get fullName => '$givenName $surname';
}

class Student extends Person {
  Student(super.givenName, super.surname, {this.grades = const []});
  final List<int> grades;
}
```

A class in Dart can only `extends` **one** superclass (single inheritance).
