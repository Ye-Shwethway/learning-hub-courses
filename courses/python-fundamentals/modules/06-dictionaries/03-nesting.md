# Nesting Lists and Dictionaries

Real-world data combines lists and dictionaries in three classic shapes:

## 1. A List of Dictionaries (Table of Records)

```python
aliens = [
    {'color': 'green', 'points': 5},
    {'color': 'yellow', 'points': 10},
    {'color': 'green', 'points': 5},
]
total = 0
for alien in aliens:
    if alien['color'] == 'green':
        total += alien['points']
print(total)
```

### Trace

1. Pass 1: `color == 'green'` -> `total` becomes `5`.
2. Pass 2: `color == 'yellow'` -> skipped.
3. Pass 3: `color == 'green'` -> `total` becomes `10` -> prints `10`.

<!-- page -->

## 2. A Dictionary of Lists & 3. A Dictionary of Dictionaries

- **Dict of lists** (one key mapped to several values): `langs = {'ada': ['python', 'dart'], 'lin': ['sql']}`.
- **Dict of dicts** (unique ID mapped to a structured record):

```python
users = {
    'ada': {'first': 'ada', 'last': 'lovelace', 'city': 'london'},
}
formatted = {}
for username, info in users.items():
    full = f"{info['first']} {info['last']}".title()
    formatted[username] = f"{full} ({info['city'].title()})"
print(formatted)
```

### Trace

1. `username = 'ada'`, `info = {'first': 'ada', 'last': 'lovelace', 'city': 'london'}`.
2. `full` becomes `'Ada Lovelace'`; `info['city'].title()` becomes `'London'`.
3. `formatted['ada']` is stored as `'Ada Lovelace (London)'` -> prints `{'ada': 'Ada Lovelace (London)'}`.

<!-- page -->

## Key Points

- Use a **list of dicts** for a sequence of structured records.
- Use a **dict of lists** when each key owns multiple values.
- Use a **dict of dicts** when each record has a unique lookup key like a username.
