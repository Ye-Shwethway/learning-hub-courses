# Runtime Type Checks & Composition Over Inheritance

When you store different subclasses in a single `List<Parent>`, Dart infers the common supertype. You can inspect an object's runtime type using `is` (which also **type-promotes** local variables):

```dart
for (final item in items) {
  if (item is Student) {
    print(item.grades); // safely promoted to Student
  }
}
```

## Prefer Composition Over Inheritance

Deep inheritance trees quickly become rigid: what if a `Student` is also a `BandMember` and an `Athlete`? Instead of stacking subclasses, **composition** gives a class fields representing its roles or capabilities:

```dart
class Role {
  const Role(this.name);
  final String name;
}

class Person {
  Person(this.name, {List<Role>? roles}) : roles = roles ?? [];
  final String name;
  final List<Role> roles;
}
```
