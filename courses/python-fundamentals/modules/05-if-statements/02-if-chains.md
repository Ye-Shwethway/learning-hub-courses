# `if-elif-else` Chains vs Independent `if`

## Exclusive Branches: `if` / `elif` / `else`

Use `if / elif / else` when **only one** branch should run — Python stops checking as soon as the first condition matches:

```python
def ticket_tier(age):
    if age < 12:
        return 'child'
    elif age < 65:
        return 'adult'
    else:
        return 'senior'

print(ticket_tier(30))
```

### Trace

1. `30 < 12` is `False` -> skips `'child'`.
2. `30 < 65` is `True` -> returns `'adult'` and skips `else`.
3. Prints `adult`.

<!-- page -->

## Independent Checks & `+=`

When **several** conditions can all be true at the same time (such as bonus power-ups), use separate `if` statements — not `elif`! Use `total += 10` as a clean shorthand for `total = total + 10`:

```python
def bonus(has_shield, has_star):
    score = 0
    if has_shield:
        score += 10
    if has_star:
        score += 50
    return score

print(bonus(True, True))
```

### Trace

1. `score` starts at `0`.
2. First `if` is `True` -> `score += 10` sets `score = 10`.
3. Second `if` is ALSO checked and is `True` -> `score += 50` sets `score = 60`.
4. Returns and prints `60`.

> **Watch out:** Using `elif` for independent bonuses stops after the first match, so a player with both shield and star would only get `10` instead of `60`!

<!-- page -->

## Key Points

- Use `if / elif / else` when exactly one mutually exclusive branch should run.
- Use separate `if` statements when multiple conditions can all apply together.
- `score += n` adds `n` to `score` in place.
