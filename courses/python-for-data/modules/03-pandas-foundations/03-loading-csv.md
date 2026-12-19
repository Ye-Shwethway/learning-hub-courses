# Loading & Inspecting CSV Files with `read_csv`

CSV is the universal interchange format for tabular data. `pd.read_csv(path)` parses headers, infers numeric types, and returns a `DataFrame`:

```python
from pathlib import Path
import pandas as pd

Path("sales.csv").write_text("day,item,units\nMon,Pen,4\nTue,Book,2\n", encoding="utf-8")
df = pd.read_csv("sales.csv")
print(df.shape)           # (2, 3)
print(list(df.columns))   # ['day', 'item', 'units']
```

Always inspect `df.shape`, `df.columns`, and `df.head()` immediately after loading a new CSV.
