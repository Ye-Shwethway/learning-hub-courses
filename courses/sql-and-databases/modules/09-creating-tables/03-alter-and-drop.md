# ALTER TABLE and DROP TABLE

Schemas evolve over time. Two DDL statements modify or remove existing tables:
- **`ALTER TABLE table ADD COLUMN col TYPE ...;`** appends a new column to every existing row. When adding a `NOT NULL` column to a populated table, you **must** supply a `DEFAULT` value so existing rows can be populated!
- **`DROP TABLE table;`** permanently deletes **both** all rows **and** the table definition itself.

<!-- page -->

## Worked Trace: Adding a `NOT NULL DEFAULT` Column

```sql
ALTER TABLE items ADD COLUMN sku TEXT NOT NULL DEFAULT 'UNSET';
SELECT id, name, sku FROM items WHERE id <= 4 ORDER BY id;
```

| id |        name         |  sku  |
|----|---------------------|-------|
|  1 | Adhesive Bandages   | UNSET |
|  2 | Gauze Pads          | UNSET |
|  3 | Antiseptic Spray    | UNSET |
|  4 | Digital Thermometer | UNSET |

All 10 existing rows immediately receive `'UNSET'` in the new `sku` column.

<!-- page -->

## `DROP TABLE` vs `DELETE FROM`

**Watch out:**
- **Confusing `DELETE FROM items;` with `DROP TABLE items;`:** `DELETE` empties the rows while keeping the table schema ready for new inserts. `DROP TABLE` erases the schema too — any later `SELECT * FROM items;` fails with `no such table: items`!
- **Adding `NOT NULL` without `DEFAULT`:** `ALTER TABLE items ADD COLUMN sku TEXT NOT NULL;` fails with `Cannot add a NOT NULL column with default value NULL`.

## Key Points
- `ALTER TABLE ... ADD COLUMN ... NOT NULL DEFAULT '...'` safely adds a required column to an existing table.
- `DROP TABLE` removes the table structure and all its data; `DELETE` removes only the rows.
