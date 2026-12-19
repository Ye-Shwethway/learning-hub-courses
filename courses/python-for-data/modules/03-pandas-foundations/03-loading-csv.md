# Loading & Inspecting CSV Files With `read_csv`

`pd.read_csv('file.csv')` reads a comma-separated file directly into a `DataFrame` with column headers from row 0. When a file uses semicolons (`;`) or tabs (`\t`) instead of commas, pass `sep=';'`:

```python
from pathlib import Path
import pandas as pd

Path('ledger.csv').write_text('item,units
Pen,4
Book,6
', encoding='utf-8')
df = pd.read_csv('ledger.csv')
print(df)
print("rows:", len(df), "cols:", list(df.columns), "units:", int(df['units'].sum()))
```

### Trace

1. `Path('ledger.csv').write_text(...)` creates the CSV file in the working directory.
2. `pd.read_csv('ledger.csv')` parses 2 rows (`Pen`, `Book`) and columns `['item', 'units']`.
3. Output: `rows: 2 cols: ['item', 'units'] units: 10`.

> **Watch out:** Reading a semicolon-delimited file without `sep=';'` jams the whole header into one single column named `'item;amount'`, causing a `KeyError` when you access `df['amount']`!

<!-- page -->

## Key Points

- Load CSV files with `pd.read_csv(path)` and inspect `len(df)` and `list(df.columns)`.
- Pass `sep=';'` (or `sep='\t'`) whenever the delimiter is not a comma.
