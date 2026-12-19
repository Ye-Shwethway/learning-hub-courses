# Filtering Rows with Conditions, `isin` & `between`

Filter rows with boolean Series just like NumPy masks (`&`, `|`, `~` with parentheses):

```python
high_priority = df[(df["dept"].isin(["ER", "ICU"])) & (df["visits"].between(10, 50))]
```

- `.isin(values)` tests membership in a list/set cleanly.
- `.between(low, high)` checks `low <= x <= high` inclusively.
