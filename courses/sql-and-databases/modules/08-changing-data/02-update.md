# UPDATE

`UPDATE` modifies existing rows that match its `WHERE` clause:

```sql
UPDATE items
SET stock = 10
WHERE id = 9;
```

## Danger: Omitting `WHERE` Rewrites the Entire Table!

If you run `UPDATE items SET stock = 10;` **without a `WHERE` clause**, SQLite cheerfully overwrites `stock` to `10` on **every single row** in `items`! Always test your `WHERE` condition with a `SELECT` first when working on real data.
