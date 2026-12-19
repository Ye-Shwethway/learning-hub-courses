# Deduplicating, Renaming & Resetting Index

Finish cleaning a table by standardizing its structure:

```python
tidy = (
    df.drop_duplicates(subset=["order_id"], keep="first")
      .rename(columns={"amt": "amount", "cat": "category"})
      .drop(columns=["temp_notes"])
      .reset_index(drop=True)
)
```

Passing `drop=True` to `reset_index` discards the old scattered row numbers instead of turning them into an extra `"index"` column.
