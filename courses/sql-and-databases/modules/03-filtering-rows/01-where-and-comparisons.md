# WHERE and Comparisons

The `WHERE` clause keeps only the rows where a condition evaluates to true:

| Operator | Meaning |
|---|---|
| `=` | Equal |
| `<>` or `!=` | Not equal |
| `<`, `<=`, `>`, `>=` | Less / greater comparisons |

```sql
SELECT name, price
FROM items
WHERE price >= 10.00;
```

## Comparing ISO Dates Stored as Text

> **SQLite note:** SQLite has no dedicated `DATE` storage class — dates are commonly stored as ISO-8601 text `'YYYY-MM-DD'`. Because year-month-day sorts alphabetically in chronological order, `sold_on >= '2026-01-12'` works cleanly!
