# Conditional Tests & Boolean Logic

Every `if` statement evaluates a **conditional test** to either `True` or `False`:
- Equality and comparisons: `==`, `!=`, `<`, `<=`, `>`, `>=`
- Logical combiners: `and` (both true), `or` (at least one true), `not` (flips boolean)
- Membership: `'mushrooms' in toppings` and `'spam' not in banned`

```python
age = 20
banned = ['Eve', 'Mallory']
name = 'eve'
banned_lower = [b.lower() for b in banned]
allowed = age >= 18 and name.lower() not in banned_lower
print(allowed)
```

### Trace

1. `banned_lower` builds `['eve', 'mallory']` via a list comprehension.
2. `age >= 18` is `True`.
3. `name.lower()` is `'eve'`, which **is** in `banned_lower`, so `not in` evaluates to `False`.
4. `True and False` evaluates to `False` -> prints `False`.

> **Watch out:** `=` assigns a value; `==` compares two values. Also, `'Eve' == 'eve'` is `False` because string comparisons are case-sensitive — normalise both sides with `.lower()` when matching names.

<!-- page -->

## Key Points

- Test equality with `==` and inequality with `!=` (never `=`).
- Combine tests with `and`, `or`, and `not`; check membership with `in` and `not in`.
- Normalise both sides with `.lower()` for case-insensitive comparisons.
