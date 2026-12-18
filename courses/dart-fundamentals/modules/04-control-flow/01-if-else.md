# Making Decisions with if / else

Programs choose what to do by testing conditions. A condition is an
expression that is `true` or `false`.

## The basic shape

```dart
var age = 20;
if (age >= 18) {
  print('adult');
} else {
  print('minor');
}
```

The `if` block runs when the condition is `true`; otherwise the `else`
block runs. The `else` part is optional.

## Comparison operators

| Operator | Meaning |
| :--- | :--- |
| `==` | equal to |
| `!=` | not equal to |
| `>` / `<` | greater / less than |
| `>=` / `<=` | greater-or-equal / less-or-equal |

Watch out: `=` assigns a value, `==` compares. `if (age = 18)` is an error.

## else if — several branches

```dart
var score = 85;
if (score >= 90) {
  print('A');
} else if (score >= 75) {
  print('B');
} else {
  print('C');
}
```

Branches are tested top to bottom; the first true one runs, and the rest
are skipped.

## Combining conditions

- `&&` — both must be true ("and")
- `||` — at least one must be true ("or")
- `!` — flips true/false ("not")

```dart
if (age >= 18 && hasTicket) {
  print('come in');
}
```

## Key points

- Conditions must be `bool` expressions.
- `==` compares; `=` assigns — never mix them up.
- Only the first matching branch of an if / else-if chain runs.
