# IN and BETWEEN

Two shorthand operators keep `WHERE` clauses readable:

- `IN (v1, v2, ...)` checks membership in a list (cleaner than chaining `OR`s). `NOT IN (...)` excludes the list.
- `BETWEEN low AND high` checks an **inclusive** range (`low <= col AND col <= high`).

```sql
SELECT name, price
FROM items
WHERE department_id IN (1, 3)
  AND price BETWEEN 4.00 AND 7.00;
```
