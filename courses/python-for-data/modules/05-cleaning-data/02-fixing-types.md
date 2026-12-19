# Fixing Types, String Cleaning & Parsing Dates

Dirty CSVs frequently store numbers as strings (`"$45"`, `"N/A"`) or dates as plain text:

- **String cleanup**: `df["dept"] = df["dept"].str.strip().str.title()`
- **Safe numeric conversion**: `pd.to_numeric(df["fee"], errors="coerce")` turns unparseable strings like `"N/A"` into `NaN` instead of crashing.
- **Date parsing**: `pd.to_datetime(df["date"])` unlocks `.dt.year`, `.dt.month`, and `.dt.day_name()`.
