# DELETE

**`DELETE FROM table WHERE condition;`** permanently removes rows matching `WHERE` while keeping the table structure intact.

<!-- page -->

## Worked Before/After Trace: Targeted `DELETE` vs Emptying a Table

1. **RIGHT — `WHERE stock = 0` removes `1` row (`Face Masks`), leaving `9` items:**

```sql
DELETE FROM items WHERE stock = 0;
SELECT COUNT(*) AS remaining_items FROM items;
```

| remaining_items |
|-----------------|
|               9 |

2. **DISASTER — `DELETE FROM sales;` with NO `WHERE` removes ALL `10` rows, leaving `0` rows:**

```sql
DELETE FROM sales;
SELECT COUNT(*) AS remaining_sales FROM sales;
```

| remaining_sales |
|-----------------|
|               0 |

Notice the `sales` table still exists (empty), unlike `DROP TABLE sales;` which destroys the table definition itself.

<!-- page -->

## `DELETE` & Foreign-Key Traps

**Watch out:**
- **`DELETE` without `WHERE` wipes the whole table:** Just like `UPDATE`, always preview your `WHERE` filter with `SELECT` first!
- **Deleting a referenced parent row:** With `PRAGMA foreign_keys = ON`, attempting to delete `items.id = 1` (`Adhesive Bandages`) fails with `FOREIGN KEY constraint failed` because rows in `sales` still point to `item_id = 1`. Delete child rows first (or only delete unreferenced rows like `Face Masks`).

## Key Points
- `DELETE FROM table WHERE condition;` removes matching rows while keeping the table schema.
- Omitting `WHERE` deletes every row in the table (leaving 0 rows).
- Foreign-key constraints block deleting parent rows still referenced by child tables.
