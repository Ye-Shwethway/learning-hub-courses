# Looping Through Keys, Values & Sets

Dictionaries expose three views for iteration:

- `for key, value in fav_langs.items():` — both key and value
- `for key in sorted(fav_langs.keys()):` — keys in sorted order
- `for val in set(fav_langs.values()):` — **unique** values only (wrapping in `set(...)` removes duplicates!)
