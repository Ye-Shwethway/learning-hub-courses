# Capstone Part 1: Load & Clean a Messy Ledger

In this 3-lesson capstone you will run a complete **Clean → Summarise → Chart** pipeline on a messy fictional shop ledger.

## Worked Mini-Example: Cleaning a 4-Row CSV End-to-End

```python
from pathlib import Path
import pandas as pd

raw_csv = "tx_id,branch,item,units,unit_price
1, north ,pen,2,$3.50
1,NORTH,pen,2,$3.50
2,south,book,bad,$10.00
3,South,cup,3,$4.00
"
Path('mini.csv').write_text(raw_csv, encoding='utf-8')
df = pd.read_csv('mini.csv')
df['branch'] = df['branch'].astype(str).str.strip().str.title()
df['item'] = df['item'].astype(str).str.strip().str.title()
df['units'] = pd.to_numeric(df['units'], errors='coerce')
df['unit_price'] = pd.to_numeric(df['unit_price'].astype(str).str.replace('$', '', regex=False).str.strip(), errors='coerce')
df = df.dropna(subset=['branch', 'units', 'unit_price']).drop_duplicates(subset=['tx_id'], keep='first').reset_index(drop=True)
df['revenue'] = (df['units'] * df['unit_price']).round(2)
print(df)
```

### Trace

1. Raw CSV has 4 rows: duplicate `tx_id=1` (`' north '` vs `'NORTH'`) and invalid `units='bad'` on row 2.
2. `.str.strip().str.title()` unifies both `' north '` and `'NORTH'` into `'North'`.
3. `to_numeric(..., errors='coerce')` turns `'bad'` into `NaN`, and `dropna` removes that row.
4. `drop_duplicates(subset=['tx_id'])` keeps only the first `tx_id=1`, leaving 2 clean rows (`North: 7.0`, `South: 12.0`).

> **Watch out:** If `'branch'` contains `NaN`, calling `df['branch'].astype(str)` turns `NaN` into the literal string `'Nan'`! Drop missing `'branch'` rows *before* or use `df['branch'].str.strip().str.title()` directly (which keeps `NaN` as `NaN` so `dropna` removes it!).

<!-- page -->

## Key Points

- Always clean casing (`.str.strip().str.title()`), coerce numeric columns, drop incomplete rows, deduplicate by ID, and reset the index before computing revenue.
- Compute `(df['units'] * df['unit_price']).round(2)` on a `.copy()` to keep the caller's DataFrame untouched.
