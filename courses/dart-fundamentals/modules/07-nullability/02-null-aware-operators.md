# Null-Aware Operators & Avoiding `!`

Writing full `if (x == null)` checks everywhere gets verbose. Dart provides four concise **null-aware operators** — each with its own exact behaviour.

## 1. If-Null Fallback (`??`)

`a ?? b` evaluates to `a` if `a` is non-null, and falls back to `b` **only** when `a` is `null`:

```dart
void main() {
  String? custom;
  String? saved = 'Light';
  print(custom ?? 'Default');
  print(saved ?? 'Default');
}
```

### Trace

1. `custom` is `null`, so `custom ?? 'Default'` returns `'Default'` -> prints `Default`.
2. `saved` is `'Light'` (non-null), so `'Default'` is never used -> prints `Light`.

<!-- page -->

## 2. Null-Aware Assignment (`??=`)

`x ??= fallback` assigns `fallback` to `x` **only if `x` is currently `null`**. If `x` already holds a non-null value, `??=` does **nothing** and leaves `x` untouched!

```dart
void main() {
  String? theme;
  String? lang = 'Dart';
  theme ??= 'dark';
  lang ??= 'Python';
  print(theme);
  print(lang);
}
```

### Trace

1. `theme` starts as `null`. `theme ??= 'dark'` sees `null` and assigns `'dark'`.
2. `lang` starts as `'Dart'` (not `null`). `lang ??= 'Python'` sees a non-null value and **skips** the assignment — `lang` stays `'Dart'`.
3. Console prints `dark` then `Dart`.

> **Watch out:** Beginners often read `??=` as a normal overwrite. Remember: `??=` means *"fill in a default ONLY if it is still null."*

<!-- page -->

## 3. Null-Aware Access (`?.`) & 4. Null-Aware Cascade (`?..`)

- **`obj?.method()`** calls `method()` if `obj` is non-null, and short-circuits to `null` (instead of crashing) if `obj` is `null`. Pair `?.` with `??` for clean one-liners:

```dart
String greetOrGuest(String? name) {
  final clean = name?.trim() ?? 'Guest';
  return 'Hello, $clean!';
}
```

### Trace

1. `greetOrGuest('  Su  ')`: `name?.trim()` returns `'Su'`, so `?? 'Guest'` is skipped -> returns `'Hello, Su!'`.
2. `greetOrGuest(null)`: `name?.trim()` short-circuits to `null`, then `?? 'Guest'` supplies `'Guest'` -> returns `'Hello, Guest!'`.

- **`obj?..a = 1..b = 2`** runs a whole cascade only when `obj` is non-null; if `obj` is `null`, the entire cascade is skipped safely.

```dart
void main() {
  List<int>? nums;
  nums
    ?..add(1)
    ..add(2);
  print(nums);
}
```

### Trace

1. `nums` is `null`, so `?..add(1)` and `..add(2)` are both skipped safely without throwing.
2. `print(nums)` outputs `null`.

<!-- page -->

## Avoiding `!` and Quick Summary

> **Watch out:** The postfix bang operator `username!` tells Dart "I swear this is not null." If `username` actually *is* `null` at runtime, your app crashes immediately with `Null check operator used on a null value`. Prefer `??`, `?.`, or explicit null checks.

| Operator | Meaning |
|---|---|
| `a ?? b` | Return `a` if non-null, otherwise `b` |
| `x ??= b` | Assign `b` to `x` only if `x` is currently `null` |
| `x?.m()` | Call `m()` if `x` is non-null, otherwise evaluate to `null` |
| `x?..m()` | Run cascade on `x` only if `x` is non-null |

## Key Points

- `??` supplies a fallback expression; `??=` assigns a default only when the variable is `null`.
- `?.` safely accesses members on nullable values; `?..` safely runs cascades.
- Avoid `!` — it crashes at runtime if the value turns out to be `null`.
