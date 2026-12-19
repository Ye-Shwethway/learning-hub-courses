# Passing Lists & Avoiding Unwanted Mutation

When you pass a list into a function, Python hands the function a **reference to the exact same list object** — NOT a copy! Any in-place change (`pop`, `append`, `items[i] = ...`) immediately mutates the caller's list.

## Trace 1: Mutating the Caller's List In Place

```python
def make_great(magicians):
    for i in range(len(magicians)):
        magicians[i] = f'The Great {magicians[i]}'
    return magicians

roster = ['Houdini', 'Blaine']
make_great(roster)
print(roster)
```

### Trace

1. `roster` is `['Houdini', 'Blaine']`.
2. `make_great(roster)` binds `magicians` to the **same** list object.
3. `i = 0` overwrites index 0 -> `roster` is now `['The Great Houdini', 'Blaine']`.
4. `i = 1` overwrites index 1 -> `roster` is now `['The Great Houdini', 'The Great Blaine']`.
5. `print(roster)` shows the caller's original variable **changed**!

<!-- page -->

## Trace 2: Protecting the Caller's List With a Copy (`[:]`)

When the caller's list must stay untouched, either pass `original[:]` at the call site OR copy `queue = messages[:]` inside the function:

```python
def send_copy(messages):
    pending = messages[:]
    sent = []
    while pending:
        sent.append(pending.pop(0))
    return sent

inbox = ['hi', 'bye']
done = send_copy(inbox)
print(done)
print(inbox)
```

### Trace

1. `pending = messages[:]` allocates a separate copy `['hi', 'bye']`.
2. The `while` loop drains `pending` into `sent = ['hi', 'bye']`.
3. `print(done)` outputs `['hi', 'bye']`, while `print(inbox)` outputs `['hi', 'bye']` — completely untouched!

> **Watch out:** Mutating a passed list unexpectedly is one of the sneakiest Python bugs. Always decide explicitly whether a function mutates in place or copies with `[:]`.

<!-- page -->

## Key Points

- Passing a list passes a reference to the caller's actual list object.
- Mutate by index (`items[i] = ...`) when in-place updates are intended.
- Copy with `items[:]` whenever the caller's original list must stay unchanged.
