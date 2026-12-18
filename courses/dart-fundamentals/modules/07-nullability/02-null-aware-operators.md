# Null-Aware Operators & Avoiding `!`

Dart includes dedicated **null-aware operators** so you can handle missing
values concisely without verbose `if / else` boilerplate:

| Operator | Name | Behavior |
| :--- | :--- | :--- |
| `??` | If-null | Returns the left value if non-null, otherwise the right fallback |
| `??=` | Null-aware assignment | Assigns the right value **only** if the variable is currently `null` |
| `?.` | Null-aware access / call | Accesses a property or method if non-null; otherwise evaluates to `null` |
| `?..` | Null-aware cascade | Runs cascades only when the receiver is non-null |

```dart
String displayName(String? nickname) => nickname?.trim() ?? 'Anonymous';
```

## The null-assertion ("bang") operator `!`

Writing `value!` tells the compiler *"trust me, this is not null."* If you are
wrong at run time, your program **crashes immediately** with a null check
error. Prefer `??`, `?.`, or an explicit `if (x != null)` check — reserve `!`
for the rare case where an invariant guarantees non-nullness and Dart's flow
analysis cannot prove it.

## Key points

- Chain `?.` with `??` for clean fallback expressions (`user?.name ?? 'Guest'`).
- `??=` fills in a default only when a variable is still `null`.
- Avoid `!` unless you are 100% certain the value cannot be `null`.
