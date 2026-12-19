# Reading Files With `pathlib.Path`

Modern Python handles file paths cleanly with `from pathlib import Path`. Two one-line methods handle most text file tasks:
- **`Path(filename).write_text(text, encoding='utf-8')`** writes a string to disk (creating the file if needed, or **overwriting** it if it already exists).
- **`Path(filename).read_text(encoding='utf-8')`** reads the entire file back as a single `str`.

Once you have the string, pair it with `.replace(old, new)`, `.splitlines()` (list of lines), or `.split()` (list of whitespace-separated words):

```python
from pathlib import Path

p = Path('demo.txt')
p.write_text('I like cats\nCats are fun', encoding='utf-8')
contents = p.read_text(encoding='utf-8')
lines = contents.replace('cats', 'dogs').splitlines()
print(lines)
print(len(contents.split()))
```

### Trace

1. `p.write_text(...)` creates `demo.txt` with two lines.
2. `p.read_text(...)` reads the text back into `contents`.
3. `.replace('cats', 'dogs').splitlines()` returns `['I like dogs', 'Cats are fun']` (note `'Cats'` with capital `C` was untouched because `.replace()` is case-sensitive).
4. `len(contents.split())` counts the 6 whitespace-separated words -> prints `6`.

> **Watch out:** `write_text()` **overwrites** an existing file immediately without warning! Also remember to specify `encoding='utf-8'` on Windows so non-ASCII characters never trigger encoding errors.

<!-- page -->

## Key Points

- Import `Path` from `pathlib` (`from pathlib import Path`).
- Use `p.write_text(...)` to write text and `p.read_text()` to read it back.
- Process file text with `.replace()`, `.splitlines()`, and `.split()`.
