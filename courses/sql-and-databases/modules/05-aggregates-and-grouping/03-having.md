# HAVING

`WHERE` filters **individual rows before grouping** — so you cannot write `WHERE SUM(qty) >= 5`.

To filter **whole groups after aggregation**, use `HAVING`:

```sql
SELECT item_id, SUM(qty) AS total_qty
FROM sales
GROUP BY item_id
HAVING SUM(qty) >= 5;
```

Think of the execution order: `FROM` -> `WHERE` (rows) -> `GROUP BY` -> `HAVING` (groups) -> `SELECT` -> `ORDER BY` -> `LIMIT`.
