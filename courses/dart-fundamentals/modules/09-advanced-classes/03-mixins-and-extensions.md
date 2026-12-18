# Mixins & Extension Methods

Because Dart allows only single inheritance, **mixins** let you share reusable
behavior across unrelated class hierarchies, and **extensions** let you add
utility methods to types you don't even own (like `String` or `int`).

## Mixins (`mixin` & `with`)

```dart
mixin Swimmer {
  String swim() => 'swimming';
}

class Duck with Swimmer {}
```

A class can mix in multiple mixins (`class Duck with Swimmer, Flyer {}`).

## Extension methods (`extension ... on ...`)

Extensions attach new methods or getters onto existing types cleanly without
subclassing or wrapper classes:

```dart
extension IntHelpers on int {
  int get doubled => this * 2;
}

// Now 7.doubled evaluates to 14!
```

## Key points

- Use `mixin` + `with` to share concrete methods across classes without deep inheritance trees.
- Use `extension Name on TargetType` to add clean helper methods to built-in or third-party types.
- Inside an extension method, `this` refers to the target value.
