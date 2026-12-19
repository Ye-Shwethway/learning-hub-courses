# Spotting & Handling Missing Values (`NaN`)

Real datasets almost always have blanks, which pandas loads as `NaN` (or `NA`):

```python
df.isna().sum()                           # missing count per column
clean = df.dropna(subset=["fee"])         # drop rows missing a required column
filled = df.fillna({"fee": df["fee"].median()})  # fill with a summary value
```

Prefer returning a new DataFrame (`df = df.dropna(...)` or `df.fillna(...)`) rather than mutating in place.
