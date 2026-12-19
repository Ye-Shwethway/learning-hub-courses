# COMMIT and ROLLBACK in Practice

Inside a SQLite session:

```sql
BEGIN;
INSERT INTO sales (id, item_id, qty, sold_on) VALUES (11, 1, 5, '2026-01-25');
UPDATE items SET stock = stock - 5 WHERE id = 1;
COMMIT;
```

Both changes land together. Conversely, ending the block with `ROLLBACK;` restores `sales` and `items` to their exact pre-`BEGIN` state.

> **Honest SQLite session note:** What if a `.sql` file executes `BEGIN;` and makes changes, then reaches the end of the file **without** `COMMIT;`? When the SQLite CLI exits, any open uncommitted transaction is **automatically rolled back**! Always close every transaction explicitly with `COMMIT;` or `ROLLBACK;`.
