# Reading Files with `pathlib.Path`

Modern Python uses `pathlib.Path` for clean, cross-platform file I/O:

```python
from pathlib import Path

path = Path("notes.txt")
contents = path.read_text(encoding="utf-8")
lines = contents.splitlines()
```

- `read_text()` reads the whole file as a single string.
- `splitlines()` breaks text into lines without leaving trailing `\n` characters.
- Because every exercise runs in a fresh temporary directory, write your fixture file first before reading it back!
