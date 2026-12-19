# Capstone Part 2: Filter, Group & Summarise

Now take the cleaned ledger from Part 1, filter out noise rows, aggregate revenue and units per branch, and compute each branch's percentage share of total revenue.

## Worked Mini-Example: Summarise & Share

```python
import pandas as pd

df = pd.DataFrame({
    'branch': ['North', 'North', 'South'],
    'units': [2, 3, 4],
    'revenue': [70.0, 80.5, 99.5],
})
summary = (
    df[df['units'] >= 1]
      .groupby('branch', as_index=False)
      .agg(total_revenue=('revenue', 'sum'), total_units=('units', 'sum'))
      .sort_values('total_revenue', ascending=False)
      .reset_index(drop=True)
)
summary['share_pct'] = (summary['total_revenue'] / summary['total_revenue'].sum() * 100).round(1)
print(summary)
```

### Trace

1. `'North'` sums to `total_revenue=150.5, total_units=5`; `'South'` sums to `99.5, 4`.
2. Grand total is `250.0`; `'North'` share is `150.5 / 250.0 * 100 = 60.2%`, `'South'` is `39.8%`.

<!-- page -->

## Key Points

- Filter first, then `.groupby('branch', as_index=False).agg(...)`, then sort and reset the index.
- Compute percentage shares cleanly with `(col / col.sum() * 100).round(1)`.
