# LIMIT and OFFSET

Pair `ORDER BY` with `LIMIT` to ask **top-N** questions:

```sql
SELECT name, price
FROM items
ORDER BY price DESC
LIMIT 3;
```

Add `OFFSET` to skip past earlier rows when paging through results (for example, page 2 of 3 items per page uses `LIMIT 3 OFFSET 3`). Always include an explicit `ORDER BY` before `LIMIT` so the slice is deterministic!
