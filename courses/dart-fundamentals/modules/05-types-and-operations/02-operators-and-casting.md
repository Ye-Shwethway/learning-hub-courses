# Type Checking, `num`, `dynamic` & `Object`

Every non-null value in Dart is a subtype of `Object` (`int` and `double` also share the parent type `num`).

## Runtime Type Checks With `is`

Use `value is Type` to test a value's runtime type safely:

```dart
String describe(Object value) {
  if (value is int) return 'integer';
  if (value is double) return 'decimal';
  if (value is String) return 'text';
  return 'other';
}
```

### Trace

1. `describe(7)` matches `value is int` -> returns `'integer'`.
2. `describe(3.14)` skips `int`, matches `double` -> returns `'decimal'`.
3. `describe(true)` matches none of the three -> returns `'other'`.

<!-- page -->

## Casting With `as` and Avoiding `dynamic`

- `value as String` tells Dart "treat this `Object` as a `String`" — it throws a `TypeError` at runtime if you guessed wrong.
- `dynamic` disables compile-time type checking completely. Prefer `Object` + `is` checks over `dynamic` so the compiler keeps protecting you.

```dart
void main() {
  Object raw = 'Dart';
  if (raw is String) {
    print(raw.length);
  }
}
```

### Trace

1. `raw` is typed as `Object`, so `raw.length` is not allowed directly.
2. Inside `if (raw is String)`, Dart automatically promotes `raw` to `String` and prints `4`.

> **Watch out:** Unlike `dynamic`, `var x = 10;` locks `x` to `int` forever — reassigning `x = 'ten';` is a compile-time error.

<!-- page -->

## Key Points

- Use `is` to check runtime types safely and unlock type promotion.
- Use `as` only when you are certain of the runtime type.
- Prefer `Object` over `dynamic` to keep static type safety.
