# Storing Structured Data with `json`

The standard library `json` module converts Python lists, dicts, strings, numbers, and booleans to JSON text and back so data survives between runs:

```python
import json
from pathlib import Path

path = Path("user.json")
path.write_text(json.dumps({"name": "Ada", "score": 95}), encoding="utf-8")

loaded = json.loads(path.read_text(encoding="utf-8"))
```
