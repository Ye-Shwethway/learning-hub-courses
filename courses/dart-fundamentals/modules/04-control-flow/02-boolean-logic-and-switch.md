# Boolean Logic, Ternary, `switch` & `enum`

Alongside `&&` (AND), Dart provides `||` (OR — true if at least one side is true) and `!` (NOT — flips `true` to `false` and `false` to `true`).

```dart
void main() {
  print(!(true && false));
  print(false || true);
}
```

### Trace

1. `true && false` evaluates to `false`; `!false` flips it to `true` -> prints `true`.
2. `false || true` evaluates to `true` -> prints `true`.

The **ternary operator** `cond ? whenTrue : whenFalse` picks between two values in a single expression (`age < 12 ? 'child' : 'adult'`).

<!-- page -->

## Multi-Way Branching With `switch` and `enum`

When comparing one value against several fixed cases, `switch` is cleaner than a long `if / else if` chain. Multiple `case` labels can share one body, and `default:` catches everything else:

```dart
String dayType(String day) {
  switch (day) {
    case 'sat':
    case 'sun':
      return 'weekend';
    default:
      return 'weekday';
  }
}
```

### Trace

1. `dayType('sat')` matches `case 'sat':`, falls into the shared body, and returns `'weekend'`.
2. `dayType('mon')` matches neither `'sat'` nor `'sun'`, enters `default:`, and returns `'weekday'`.

An **`enum`** (`enum Weather { sunny, rainy, cloudy }`) defines a fixed set of named constants that pair cleanly with `switch`.

> **Watch out:** Always include a `default:` branch when switching over open types like `String` or `int`, otherwise unmatched values fall through without returning a result.

<!-- page -->

## Key Points

- `!` negates a boolean; `&&` requires both; `||` requires at least one.
- `cond ? a : b` chooses between two expressions inline.
- `switch` matches one value against fixed `case` labels plus `default:`.
