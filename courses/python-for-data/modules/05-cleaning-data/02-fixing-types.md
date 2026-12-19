# Fixing Types, String Cleaning & Parsing Dates

Currency symbols (`'$12.50'`), stray spaces, and bad entries like `'unknown'` arrive as text columns. Clean them in two steps:
1. Vectorised string cleaning via **`.str`**: `.str.replace('$', '', regex=False).str.strip()`.
2. Safe numeric conversion via **`pd.to_numeric(..., errors='coerce')`** — invalid strings become `NaN` instead of crashing!

```python
import pandas as pd

df = pd.DataFrame({'raw_price': [' $12.50 ', '$7.50', 'unknown']})
cleaned = df['raw_price'].str.replace('$', '', regex=False).str.strip()
nums = pd.to_numeric(cleaned, errors='coerce')
print("Before:", df['raw_price'].tolist())
print("After: ", nums.tolist())
print("valid:", int(nums.notna().sum()), "total:", round(float(nums.sum()), 2))
```

### Trace

1. `.str.replace('$', '', regex=False).str.strip()` turns the column into `['12.50', '7.50', 'unknown']`.
2. `pd.to_numeric(..., errors='coerce')` converts `'12.50'` -> `12.5`, `'7.50'` -> `7.5`, and `'unknown'` -> `NaN`.
3. `nums.notna().sum()` is `2`, and `nums.sum()` ignores `NaN` -> `20.0`.

> **Watch out:** Always pass `regex=False` when calling `.str.replace('$', '', regex=False)` — in regex mode, `$` means "end of string", so `'$12.50'` would stay `'$12.50'`!

<!-- page -->

## Parsing Dates With `pd.to_datetime()` & `.dt`

Convert date strings into real timestamps with `pd.to_datetime(df['date'])`, then extract calendar parts via **`.dt`** (`.dt.year`, `.dt.month`, `.dt.day`):

```python
import pandas as pd

df = pd.DataFrame({'date': ['2026-01-05', '2026-01-19', '2026-02-02']})
months = pd.to_datetime(df['date']).dt.month
print({int(m): int(c) for m, c in months.value_counts().items()})
```

### Trace

1. `pd.to_datetime(df['date']).dt.month` produces `[1, 1, 2]`.
2. `.value_counts()` counts two January rows and one February row -> `{1: 2, 2: 1}`.

<!-- page -->

## Key Points

- Clean messy text columns with `.str.replace(..., regex=False).str.strip()` before parsing.
- Use `pd.to_numeric(s, errors='coerce')` so bad text becomes `NaN` instead of raising `ValueError`.
- Parse date columns with `pd.to_datetime(...)` and extract fields via `.dt.month` / `.dt.year`.
