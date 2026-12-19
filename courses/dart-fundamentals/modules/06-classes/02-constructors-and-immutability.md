# Constructors & Immutability

A **constructor** initialises a new object at creation time. Prefixing parameters with `this.` assigns them straight to fields with zero boilerplate:

```dart
class Profile {
  const Profile(this.name, this.level);

  final String name;
  final int level;
}
```

### Trace

When you write `const p = Profile('Aung', 3);`, Dart assigns `p.name = 'Aung'` and `p.level = 3` before the object is handed back. Because every field is `final`, `p` is **immutable** — its fields can never be mutated later — which allows the constructor to be marked `const`.

> **Watch out:** Adding `const` to a constructor when even one field is *not* `final` is a compile error. Every instance field in a `const` class must be `final`.

<!-- page -->

## Named & Forwarding Constructors

Dart classes can define **named constructors** (`ClassName.specialName(...)`) for alternative creation paths. A named constructor can **forward** to the main constructor with `: this(...)`:

```dart
class Profile {
  const Profile(this.name, this.level);

  const Profile.starter(String name) : this(name, 1);

  final String name;
  final int level;
}

void main() {
  const guest = Profile.starter('Lin');
  print('${guest.name} (Lv ${guest.level})');
}
```

### Trace

1. `Profile.starter('Lin')` forwards straight to `Profile('Lin', 1)`.
2. `guest.name` is `'Lin'` and `guest.level` is `1`.
3. `print(...)` outputs `Lin (Lv 1)`.

<!-- page -->

## Key Points

- Use `this.field` parameters for concise constructors.
- Mark all fields `final` to enable `const` constructors and immutable objects.
- Use named constructors (`ClassName.name(...)`) and `: this(...)` forwarding to avoid duplicating setup logic.
