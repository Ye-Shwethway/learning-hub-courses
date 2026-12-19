# Writing Multi-Line & Appending to Files

## Multi-Line Writes vs Appending

- **`Path(filename).write_text('\n'.join(lines))`** writes a fresh file — **replacing** any previous contents completely.
- To **keep** existing lines and add new entries at the end (like a log file), open the file in **append mode (`'a'`)** inside a `with` block so Python closes it automatically:

```python
from pathlib import Path

def append_log(filename, entry):
    with Path(filename).open('a', encoding='utf-8') as f:
        f.write(entry + '\n')

append_log('events.log', 'started')
append_log('events.log', 'finished')
print(Path('events.log').read_text(encoding='utf-8'))
```

### Trace

1. First call opens `'events.log'` in `'a'` mode, writes `'started\n'`, and closes the file.
2. Second call opens `'events.log'` at the end, appends `'finished\n'`, and closes it.
3. Reading it back preserves both lines (`started` and `finished`).

> **Watch out:** Calling `Path('notes.txt').write_text('new')` when `notes.txt` already holds `'old'` **erases `'old'`** completely. Use `.open('a', ...)` whenever you want to append!

<!-- page -->

## Key Points

- `write_text()` replaces the entire file; `open('a', encoding='utf-8')` appends to the end.
- Always use `with ... as f:` so files are closed cleanly even if an error occurs.
