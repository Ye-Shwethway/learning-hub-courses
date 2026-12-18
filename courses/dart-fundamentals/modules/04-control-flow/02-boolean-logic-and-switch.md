# Boolean Logic, Ternary, `switch` & `enum`

Beyond basic `if / else` branches, Dart gives you compact ways to combine
conditions and handle fixed sets of cases cleanly.

## Boolean operators

Combine `bool` comparisons (`==`, `!=`, `<`, `<=`, `>`, `>=`) with:

- `&&` (AND) — true only when **both** sides are true.
- `||` (OR) — true when **either** side is true.
- `!` (NOT) — flips `true` to `false` and `false` to `true`.

## The ternary operator (`condition ? a : b`)

When choosing between two short values, the ternary operator replaces a four-line
`if / else`:

```dart
var status = score >= 60 ? 'pass' : 'fail';
```

## `switch` statements and `enum`

When branching on several exact values, `switch` is cleaner than a long chain
of `else if`:

```dart
switch (day) {
  case 'sat':
  case 'sun':
    print('weekend');
    break;
  default:
    print('weekday');
}
```

When a value can only be one of a fixed set of choices (like traffic lights or
weather states), define an `enum` so invalid strings become impossible:

```dart
enum TrafficLight { red, yellow, green }
```

## Key points

- Use `&&`, `||`, and `!` to compose Boolean conditions.
- Use `condition ? ifTrue : ifFalse` for concise two-way value selection.
- Use `switch` for multi-way exact matches and `enum` for fixed sets of named values.
