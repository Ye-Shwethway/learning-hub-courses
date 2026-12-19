# Making Decisions with `if` / `else`

An `if / else if / else` chain checks boolean conditions from top to bottom and executes **only the first branch that evaluates to `true`**:

```dart
void main() {
  var score = 85;
  if (score >= 90) {
    print('A');
  } else if (score >= 80) {
    print('B');
  } else {
    print('C');
  }
}
```

### Trace

1. `score >= 90` (`85 >= 90`) is `false` -> skip `'A'`.
2. `score >= 80` (`85 >= 80`) is `true` -> print `B` and **skip** `else`.

> **Watch out:** Order matters! If you check `score >= 70` *before* `score >= 90`, a score of `95` will match `>= 70` first and never reach the `'A'` branch.

<!-- page -->

## Combining Conditions With `&&`

Use `&&` (logical AND) when **both** conditions must be true:

```dart
String doorPolicy(int age, bool hasTicket) {
  if (age >= 18 && hasTicket) {
    return 'come in';
  }
  return 'sorry';
}
```

### Trace

1. `doorPolicy(20, true)`: `20 >= 18` is `true` AND `hasTicket` is `true` -> returns `'come in'`.
2. `doorPolicy(20, false)`: `hasTicket` is `false` -> returns `'sorry'`.
3. `doorPolicy(16, true)`: `16 >= 18` is `false` -> short-circuits and returns `'sorry'`.

<!-- page -->

## Key Points

- `if / else if / else` runs the first matching branch and skips the rest.
- Comparison operators (`<`, `<=`, `>`, `>=`, `==`, `!=`) produce `bool` values.
- `&&` requires both sides to be `true`.
