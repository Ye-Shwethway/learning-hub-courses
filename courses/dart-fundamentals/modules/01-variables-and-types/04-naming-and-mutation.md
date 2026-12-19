# Naming Rules, Increment & Constants

Dart follows **`lowerCamelCase`** for variables and functions (`totalMinutes`, `fahrenheitToCelsius`): start with a lowercase letter and capitalise each following word. Names cannot start with a digit or contain spaces.

## Compound Assignment & Increment

Instead of writing `counter = counter + 5;`, Dart provides compact shorthands:
- `counter += 5;` adds `5` to `counter`.
- `counter -= 3;` subtracts `3`.
- `counter++;` adds `1` (`counter--` subtracts `1`).

```dart
void main() {
  var score = 10;
  score += 5;
  score -= 2;
  score++;
  print(score);
}
```

### Trace

1. `score` starts at `10`.
2. `score += 5` updates `score` to `15`.
3. `score -= 2` updates `score` to `13`.
4. `score++` updates `score` to `14`.
5. `print(score)` outputs `14`.

<!-- page -->

## Revisiting `const` vs `final` With Runtime Values

A common beginner mistake is trying to mark a runtime value like `DateTime.now()` as `const`. Because `DateTime.now()` only exists when the program executes, it cannot be known at compile time — use `final` instead:

```dart
void main() {
  final startedAt = DateTime.now();
  const maxRetries = 3;
  print(maxRetries);
  print(startedAt.year > 2020);
}
```

### Trace

1. `startedAt` captures the current timestamp once at runtime and locks it.
2. `maxRetries` is a compile-time constant `3`.
3. Line 4 prints `3`; line 5 prints `true`.

> **Watch out:** You cannot use `+=` or `++` on a `final` or `const` variable because both operators reassign the variable.

<!-- page -->

## Key Points

- Name variables and functions in `lowerCamelCase`.
- Use `+=`, `-=`, `++`, and `--` to update mutable (`var`) variables concisely.
- Use `final` (not `const`) for values computed at runtime such as `DateTime.now()`.
