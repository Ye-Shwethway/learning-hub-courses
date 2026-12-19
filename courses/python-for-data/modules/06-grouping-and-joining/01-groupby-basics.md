# Split-Apply-Combine with `groupby()`

`groupby` splits a table into groups by one or more key columns, applies an aggregation (`sum`, `mean`, `count`), and combines the results:

```python
totals = df.groupby("dept")["fee"].sum()
averages = df.groupby("dept")["fee"].mean()
```

Each result is a `Series` indexed by the group keys (`dept`).
