# Storing Structured Data With `json`

Plain text files only store strings. Python's built-in `json` module converts dictionaries, lists, numbers, and booleans into portable JSON text and back again:

- **`json.dumps(obj)`** ("dump string") serializes a Python dict/list into a JSON string.
- **`json.loads(text)`** ("load string") parses a JSON string back into Python dicts/lists.
- **`Path(filename).exists()`** checks whether a file exists before reading it (so you can return `None` cleanly when no saved file exists yet).

```python
import json
from pathlib import Path

def save_favorite(filename, number):
    Path(filename).write_text(json.dumps({'favorite': number}), encoding='utf-8')

def load_favorite(filename):
    p = Path(filename)
    if not p.exists():
        return None
    data = json.loads(p.read_text(encoding='utf-8'))
    return data['favorite']

save_favorite('fav.json', 7)
print(load_favorite('fav.json'))
print(load_favorite('no_such_file.json'))
```

### Trace

1. `save_favorite('fav.json', 7)` turns `{'favorite': 7}` into `'{"favorite": 7}'` and writes it to `fav.json`.
2. `load_favorite('fav.json')` sees `p.exists() == True`, parses `'{"favorite": 7}'` back into a Python dict, and returns `7`.
3. `load_favorite('no_such_file.json')` sees `p.exists() == False` and returns `None` without crashing.

> **Watch out:** `json.dumps` / `json.loads` work on **strings** (ending in `s`), whereas `json.dump` / `json.load` expect an open file object. Pairing `Path.write_text` + `json.dumps` and `Path.read_text` + `json.loads` is concise and clean.

<!-- page -->

## Key Points

- `json.dumps(data)` converts Python dicts/lists to a JSON string; `json.loads(text)` converts JSON text back.
- Check `Path(filename).exists()` (or catch `FileNotFoundError`) and return `None` when a data file does not exist yet.
