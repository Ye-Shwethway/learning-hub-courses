# Writing Multi-Line Files

`Path.write_text(contents)` creates the file if it does not exist, or **overwrites** it if it already exists:

```python
from pathlib import Path

lines = ["Ada", "Grace", "Linus"]
Path("guest_book.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
```

To append without overwriting, open the path with `path.open("a", encoding="utf-8")` inside a `with` block so Python closes the file automatically.
