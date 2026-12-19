# Dictionary Basics & Safe Lookups

A **dictionary** (`dict`) stores **key-value pairs** inside `{key: value}` — ideal for structured records like settings or game objects:

```python
alien = {'x': 10, 'speed': 'fast'}
alien['x'] = alien['x'] + 3
print(alien['x'])
```

### Trace

1. `alien` maps `'x'` -> `10` and `'speed'` -> `'fast'`.
2. `alien['x']` is updated from `10` to `13`.
3. Prints `13`.

<!-- page -->

## Safe Lookups With `.get(key, default)`

Reading a missing key with `config['theme']` crashes with a **`KeyError`**. Calling `config.get('theme', 'light')` safely returns `'light'` when `'theme'` is absent:

```python
config = {'lang': 'en'}
print(config.get('lang', 'unset'))
print(config.get('theme', 'unset'))
```

### Trace

1. `'lang'` exists -> `config.get('lang', 'unset')` returns `'en'`.
2. `'theme'` is missing -> `config.get('theme', 'unset')` returns `'unset'` without raising `KeyError`.

> **Watch out:** Using `d[key]` on an uncertain key raises `KeyError`; prefer `d.get(key, fallback)` whenever a key might be missing.

<!-- page -->

## Key Points

- Dictionaries map unique keys to values (`{'k': v}`) and can be updated via `d[k] = new_val` or removed with `del d[k]`.
- Use `d.get(key, default)` for safe lookups that never raise `KeyError`.
