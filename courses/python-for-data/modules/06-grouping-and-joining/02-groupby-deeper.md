# Named Aggregations & Multi-Key Groupby

Use `.agg(...)` to compute multiple summary metrics in one pass and turn the result back into a clean flat DataFrame with `.reset_index()`:

```python
summary = (
    df.groupby("dept", as_index=False)
      .agg(total_fee=("fee", "sum"), avg_fee=("fee", "mean"), visits=("fee", "count"))
      .sort_values("total_fee", ascending=False)
)
```

You can also group by two keys (`df.groupby(["branch", "dept"], as_index=False)`) to break totals down across two dimensions.
