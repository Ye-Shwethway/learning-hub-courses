# Using `while` Loops With Lists & Dicts

Because modifying a list during a `for` loop is unsafe, `while` loops are the idiomatic tool for draining a queue or removing every copy of a value.

## Removing Every Occurrence & Draining a Queue

`items.remove('pastrami')` only removes the **first** match — wrap it in `while 'pastrami' in items:` to remove **all** of them! Then drain the remaining items with `while queue: finished.append(queue.pop(0))`:

```python
orders = ['tuna', 'pastrami', 'ham', 'pastrami']
pending = orders[:]
while 'pastrami' in pending:
    pending.remove('pastrami')
finished = []
while pending:
    finished.append(pending.pop(0))
print(finished)
```

### Trace

1. `pending` copies `orders` so the caller's list stays safe.
2. First `while` removes both `'pastrami'` entries -> `pending = ['tuna', 'ham']`.
3. Second `while` pops `'tuna'` then `'ham'` from the front -> `finished = ['tuna', 'ham']`, `pending = []`.
4. Prints `['tuna', 'ham']`.

<!-- page -->

## Populating a Dictionary With a `while` Loop

```python
responses = [('Ada', 'Kyoto'), ('Lin', 'Oslo'), ('Ada', 'Bagan')]
poll = {}
i = 0
while i < len(responses):
    name, dest = responses[i]
    poll[name] = dest
    i += 1
print(poll)
```

### Trace

1. Pass 1: `poll['Ada'] = 'Kyoto'`.
2. Pass 2: `poll['Lin'] = 'Oslo'`.
3. Pass 3: `poll['Ada'] = 'Bagan'` overwrites Ada's earlier choice -> prints `{'Ada': 'Bagan', 'Lin': 'Oslo'}`.

<!-- page -->

## Key Points

- `while val in items: items.remove(val)` removes **every** occurrence of `val`.
- `while pending: finished.append(pending.pop(0))` drains a list safely in FIFO order.
- Work on `orders[:]` when the caller's original list must stay intact.
