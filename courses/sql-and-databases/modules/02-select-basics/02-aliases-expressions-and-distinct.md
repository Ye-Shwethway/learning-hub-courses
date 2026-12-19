# Aliases, Expressions, and DISTINCT

The `SELECT` list can compute new values on the fly and give them readable column names with `AS`:

```sql
SELECT name, price * stock AS stock_value
FROM items;
```

## Removing Duplicates With `DISTINCT`

If you select `department_id` from `items`, `1`, `2`, and `3` each appear three times. Adding `DISTINCT` right after `SELECT` collapses duplicate rows so each unique value appears once:

```sql
SELECT DISTINCT department_id
FROM items;
```
