# DELETE

`DELETE FROM` removes rows matching `WHERE`:

```sql
DELETE FROM items
WHERE stock = 0;
```

Just like `UPDATE`, running `DELETE FROM items;` without a `WHERE` clause wipes **every row** in the table — and outside a transaction, there is **no undo**! Also note that if `PRAGMA foreign_keys = ON`, SQLite refuses to delete a parent row (like an item) while child rows in `sales` still reference it.
