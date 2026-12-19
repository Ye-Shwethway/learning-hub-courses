# Changing, Adding & Removing Elements

Lists are **mutable** — you can replace, add, or remove items in place.

## Replacing, Appending & Inserting

- `items[i] = val` replaces the element at index `i`.
- `items.append(val)` adds `val` to the **end**.
- `items.insert(0, val)` inserts `val` at index `0`, shifting existing items right.

```python
guests = ['Ada', 'Lin']
guests[1] = 'Grace'
guests.append('Ken')
guests.insert(0, 'VIP')
print(guests)
```

### Trace

1. `guests` starts as `['Ada', 'Lin']`.
2. `guests[1] = 'Grace'` replaces `'Lin'` -> `['Ada', 'Grace']`.
3. `guests.append('Ken')` adds `'Ken'` at the end -> `['Ada', 'Grace', 'Ken']`.
4. `guests.insert(0, 'VIP')` puts `'VIP'` at index `0` -> prints `['VIP', 'Ada', 'Grace', 'Ken']`.

<!-- page -->

## Removing: `del`, `.pop()`, and `.remove()`

- `del items[0]` deletes the item at index `0` and discards it.
- `items.pop()` removes **and returns** the last item (or `items.pop(0)` for index `0`).
- `items.remove(val)` removes the **first** matching value `val` — raising `ValueError` if `val` is absent!

```python
tasks = ['email', 'code', 'test']
last = tasks.pop()
del tasks[0]
print(last, tasks)
```

### Trace

1. `tasks.pop()` removes `'test'` and stores it in `last`; `tasks` is now `['email', 'code']`.
2. `del tasks[0]` deletes `'email'`; `tasks` is now `['code']`.
3. Prints `test ['code']`.

<!-- page -->

## Working on a Copy (`[:]`) & Safe Removal (`if x in items`)

- **Slice-copy preview** *(full slicing in Module 04)*: `updated = guests[:]` makes a fresh copy so modifying `updated` does **not** alter `guests`.
- **Membership preview** *(full conditionals in Module 05)*: check `if cancelled in updated:` before calling `updated.remove(cancelled)` so missing items never raise `ValueError`.

```python
def remove_if_present(guests, cancelled):
    updated = guests[:]
    if cancelled in updated:
        updated.remove(cancelled)
    return updated

orig = ['Ada', 'Bob']
print(remove_if_present(orig, 'Bob'))
print(orig)
```

### Trace

1. `updated = guests[:]` creates an independent copy `['Ada', 'Bob']`.
2. `'Bob' in updated` is true -> `updated.remove('Bob')` leaves `['Ada']`.
3. Prints `['Ada']`, while `orig` is still `['Ada', 'Bob']`!

> **Watch out:** Writing `updated = guests` does **not** copy the list — both names point to the exact same list, so mutating `updated` silently mutates `guests`! Always copy with `guests[:]`.

<!-- page -->

## Key Points

- Replace with `items[i] = v`, add at the end with `.append(v)`, or insert at a position with `.insert(i, v)`.
- Use `.pop()` when you need the removed value, `del items[i]` to discard by index, and `if v in items: items.remove(v)` to remove safely by value.
- Copy a list with `items[:]` before modifying it if the caller's list must stay unchanged.
