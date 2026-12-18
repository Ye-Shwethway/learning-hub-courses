# Type Checking, `num`, `dynamic` & `Object`

Dart's type hierarchy lets you write flexible code without giving up safety.

## `num`: the parent of `int` and `double`

Both `int` and `double` are subtypes of `num`. A `num` variable can hold
either whole numbers or decimals, while still rejecting unrelated types like
`String`:

```dart
num measurement = 10;
measurement = 10.5; // valid
```

## Runtime type checks with `is`

Use `is` to inspect a value's runtime type. Inside an `if (value is int)`
block, Dart automatically promotes `value` to `int`:

```dart
Object item = 42;
if (item is int) {
  print(item.isEven); // safe: Dart knows item is an int here
}
```

## `Object` vs `dynamic`

- `Object` (or `Object?` when `null` is allowed) is the root of Dart's type
  tree. The compiler forces you to check the type before calling type-specific
  methods.
- `dynamic` turns off static type checking for that variable — errors only
  appear when the program crashes at run time. Avoid `dynamic` unless you have
  a specific interoperability reason.

## Key points

- `num` accepts both `int` and `double`, but not `String`.
- Use `is` to check a value's type safely at run time.
- Prefer `Object` + `is` checks over `dynamic` so the compiler keeps catching mistakes.
