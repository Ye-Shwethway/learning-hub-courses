# ORDER BY

Without `ORDER BY`, SQL makes **no guarantee** about the order of returned rows. Add `ORDER BY` to sort explicitly:

- `ASC` (ascending, the default): smallest to largest / A to Z.
- `DESC` (descending): largest to smallest / Z to A.

You can sort by multiple keys to break ties predictably:

```sql
SELECT name, price
FROM items
ORDER BY price DESC, name ASC;
```

In this module, row order **is** what is being graded, so every query must carry the explicit `ORDER BY` that produces the exact sequence.
