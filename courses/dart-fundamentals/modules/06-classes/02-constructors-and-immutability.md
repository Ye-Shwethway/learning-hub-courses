# Constructors & Immutability

A **constructor** initializes a new object when it is created. Dart offers
concise syntax so you rarely write repetitive boilerplate.

## Short-form & named constructors

Prefix constructor parameters with `this.` to assign directly to fields. You
can also add **named constructors** (`ClassName.name(...)`) for clarity or
alternative creation paths, and **forward** one constructor to another with
`: this(...)`:

```dart
class User {
  const User({required this.id, required this.name});

  const User.guest() : this(id: 0, name: 'Guest');

  final int id;
  final String name;
}
```

Marking all fields `final` and adding `const` to the constructor makes instances
**immutable** and eligible for compile-time canonicalization.

## Initializer lists & `factory` constructors

- An **initializer list** (`: assert(...), field = expr`) runs *before* the
  constructor body — ideal for computing derived `final` fields.
- A **`factory` constructor** can run custom logic (such as parsing a `Map`,
  validating input, or returning a cached instance) before returning an object:

```dart
factory User.fromMap(Map<String, Object> data) {
  return User(id: data['id'] as int, name: data['name'] as String);
}
```

## Key points

- Use `this.field` in constructors for concise initialization.
- Named constructors clarify intent and can forward via `: this(...)`.
- Make fields `final` with a `const` constructor whenever objects do not need to mutate.
- Use `factory` constructors when creation requires parsing, validation, or caching.
