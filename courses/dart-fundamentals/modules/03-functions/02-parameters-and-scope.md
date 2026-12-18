# Optional, Named & Default Parameters

Dart lets you design function signatures that read almost like plain English at
the call site.

## Positional vs named parameters

- **Required positional** parameters are passed in order: `add(2, 3)`.
- **Optional positional** parameters are wrapped in `[...]`, usually with a
  default value:

```dart
String pad(String text, [int width = 10]) => text.padLeft(width);
```

- **Named parameters** are wrapped in `{...}` and passed by name, making call
  sites self-documenting. Give each one either a default value or the
  `required` keyword:

```dart
String formatOrder(String item, {required int qty, String currency = 'USD'}) {
  return '$qty x $item ($currency)';
}
```

## Pure functions and avoiding side effects

A **side effect** is anything a function changes outside its own return value
(mutating global variables, writing files, printing to console). Whenever
possible, keep functions short, focused on a single job, and free of hidden
side effects so they are easy to test and reuse.

## Key points

- Wrap named parameters in `{...}`; mark mandatory ones with `required`.
- Supply default values (`int count = 1`) for optional parameters.
- Prefer pure functions that compute and return a result without hidden side effects.
