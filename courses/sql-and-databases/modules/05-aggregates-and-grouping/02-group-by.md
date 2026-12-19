# GROUP BY

`GROUP BY` splits rows into buckets sharing the same key and computes one aggregate row per bucket:

```sql
SELECT department_id, COUNT(*) AS item_count, SUM(stock) AS total_stock
FROM items
WHERE department_id IS NOT NULL
GROUP BY department_id;
```

**Rule of thumb:** every column in your `SELECT` list should either appear in `GROUP BY` or be wrapped inside an aggregate function (`COUNT`, `SUM`, `AVG`, `MIN`, `MAX`). Selecting an ungrouped column like `name` alongside `GROUP BY department_id` is ambiguous (MySQL strict mode rejects it; SQLite picks an arbitrary row).
