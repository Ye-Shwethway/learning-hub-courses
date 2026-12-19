# Sorting, `value_counts()` & Distinct Values

## Multi-Key Sorting With `.sort_values(...)`

Sort a DataFrame by one or more columns with per-column directions using lists for `by` and `ascending`:

```python
import pandas as pd

df = pd.DataFrame({
    'product': ['Pen', 'Book', 'Lamp', 'Cup'],
    'revenue': [120, 300, 300, 80],
})
ranked = df.sort_values(['revenue', 'product'], ascending=[False, True])
print(ranked)
print("top 2:", ranked['product'].head(2).tolist())
```

### Trace

1. `'Book'` and `'Lamp'` tie at `revenue = 300`; the tie-breaker `product` ascending puts `'Book'` before `'Lamp'`.
2. `ranked['product'].head(2).tolist()` returns `['Book', 'Lamp']`.

<!-- page -->

## Frequency Tables With `.value_counts()` & `.nunique()`

- **`df[col].value_counts()`** counts how many times each unique value appears (sorted most-frequent first).
- **`df[col].nunique()`** returns the count of distinct non-null values.

```python
import pandas as pd

df = pd.DataFrame({'dept': ['Lab', 'Cardio', 'Lab', 'Dental', 'Lab']})
print("unique:", int(df['dept'].nunique()))
print("counts:", {k: int(v) for k, v in df['dept'].value_counts().items()})
```

### Trace

1. Distinct departments are `Lab`, `Cardio`, `Dental` -> `unique: 3`.
2. `value_counts()` counts `Lab: 3, Cardio: 1, Dental: 1`.

> **Watch out:** `.sort_values(...)` returns a **new** sorted DataFrame and leaves `df` unchanged unless you assign it (`ranked = df.sort_values(...)`).

<!-- page -->

## Key Points

- Sort with tie-breakers via `df.sort_values(['col1', 'col2'], ascending=[False, True])`.
- Use `.value_counts()` for frequency counts and `.nunique()` for the number of distinct values.
