# Looping Through Dictionaries

Dictionaries provide three clean iteration views: `.items()` (key-value pairs), `.keys()` (keys), and `.values()` (values).

## Looping Over Key-Value Pairs With `.items()` & `sorted()`

```python
rivers = {'nile': 'egypt', 'ayeyarwady': 'myanmar'}
for river in sorted(rivers.keys()):
    country = rivers[river]
    print(f'The {river.title()} runs through {country.title()}.')
```

### Trace

1. `sorted(rivers.keys())` yields `['ayeyarwady', 'nile']` in alphabetical order.
2. Pass 1: `river = 'ayeyarwady'`, `country = 'myanmar'` -> prints `The Ayeyarwady runs through Myanmar.`.
3. Pass 2: `river = 'nile'`, `country = 'egypt'` -> prints `The Nile runs through Egypt.`.

<!-- page -->

## Deduplicating Values With `set(d.values())`

When multiple keys share the same value (like several people choosing `'python'`), wrapping `poll.values()` in `set(...)` keeps each unique value once:

```python
poll = {'ada': 'python', 'lin': 'dart', 'ken': 'python'}
unique = sorted(set(poll.values()))
print(unique)
```

### Trace

1. `poll.values()` yields `('python', 'dart', 'python')`.
2. `set(...)` removes the duplicate `'python'` -> `{'python', 'dart'}`.
3. `sorted(...)` turns the set into an alphabetical list -> prints `['dart', 'python']`.

> **Watch out:** Looping directly over `for x in my_dict:` iterates over **keys only**, not `(key, value)` pairs! Always call `.items()` when you need both key and value.

<!-- page -->

## Key Points

- Use `for k, v in d.items():` to unpack keys and values together.
- Use `sorted(d.keys())` (or `sorted(d.items())`) for deterministic alphabetical order.
- Use `sorted(set(d.values()))` to get a sorted list of unique values.
