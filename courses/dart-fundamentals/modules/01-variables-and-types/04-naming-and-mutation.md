# Naming Rules, Increment & Constants

Good variable names make code readable without extra comments, and Dart's
compound operators keep state updates short and clear.

## Naming conventions

Dart uses **lowerCamelCase** for variables, constants, and functions:

- Start with a lowercase letter and capitalize each new word: `totalScore`, `maxRetryCount`.
- Names may contain letters, digits, and underscores, but cannot start with a digit.
- Avoid reserved keywords like `class`, `return`, or `if`.

## Updating variables concisely

Instead of writing `count = count + 1`, use compound assignment or increment
operators:

```dart
var count = 10;
count += 5;  // 15
count -= 3;  // 12
count++;     // 13
count--;     // 12
```

## Choosing `const` vs `final` vs `var`

Prefer the most restrictive declaration that fits:

1. Use `const` when the value is known before the program ever runs (e.g. `const taxRate = 0.08;`).
2. Use `final` when the value is computed once at run time and never reassigned (e.g. `final startedAt = DateTime.now();`).
3. Use `var` (or an explicit mutable type) only when the variable genuinely needs to change.

## Key points

- Follow `lowerCamelCase` for variables and functions.
- `+=`, `-=`, `++`, and `--` update mutable variables cleanly.
- Reach for `const` first, `final` second, and `var` only when mutation is needed.
