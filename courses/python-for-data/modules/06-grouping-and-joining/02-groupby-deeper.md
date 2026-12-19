# Named Aggregations & Multi-Key Groupby

## Multiple Summary Columns With `.agg(...)` and `as_index=False`

Compute several statistics in one pass with **named aggregations** `new_col=('source_col', 'func')`. Passing `as_index=False` keeps the group key as a normal column instead of turning it into the index:

```python
import pandas as pd

df = pd.DataFrame({
    'dept': ['Lab', 'Cardio', 'Lab'],
    'fee': [20.0, 90.0, 30.0],
})
summary = (
    df.groupby('dept', as_index=False)
      .agg(total_fee=('fee', 'sum'), visit_count=('fee', 'count'))
      .sort_values('total_fee', ascending=False)
      .reset_index(drop=True)
)
print(summary)
```

### Trace

1. `'Cardio'` has `total_fee=90.0, visit_count=1`; `'Lab'` has `total_fee=50.0, visit_count=2`.
2. Sorting by `total_fee` descending puts `'Cardio'` at row 0 and `'Lab'` at row 1.

<!-- page -->

## Grouping by Multiple Keys

Passing a list of keys `df.groupby(['branch', 'category'])['sales'].sum()` produces a `Series` whose index keys are `(branch, category)` tuples:

```python
import pandas as pd

df = pd.DataFrame({
    'branch': ['North', 'North', 'South'],
    'category': ['Books', 'Books', 'Music'],
    'sales': [10, 15, 8],
})
totals = df.groupby(['branch', 'category'])['sales'].sum()
print({k: int(v) for k, v in totals.items()})
```

### Trace

1. `('North', 'Books')` sums `10 + 15 = 25`; `('South', 'Music')` sums `8`.
2. Prints `{('North', 'Books'): 25, ('South', 'Music'): 8}`.

<!-- page -->

## Key Points

- Use `df.groupby('col', as_index=False).agg(out_name=('src', 'sum'), ...)` for clean multi-metric summary tables.
- Grouping by `['col1', 'col2']` produces tuple keys `(val1, val2)`.
