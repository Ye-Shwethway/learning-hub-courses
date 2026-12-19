# Sorting, `value_counts` & Distinct Values

- `df.sort_values(by=["dept", "fee"], ascending=[True, False])` orders rows by one or more columns (returning a new DataFrame).
- `df["col"].value_counts()` counts occurrences of each category, sorted from most frequent to least frequent.
- `df["col"].unique()` lists distinct values; `df["col"].nunique()` returns how many distinct values exist.
