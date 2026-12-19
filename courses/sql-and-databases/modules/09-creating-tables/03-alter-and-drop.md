# ALTER TABLE and DROP TABLE

Schemas evolve over time:
- `ALTER TABLE items ADD COLUMN sku TEXT DEFAULT 'UNSET';` adds a new column to an existing table without losing its rows.
- `DROP TABLE old_table;` permanently removes both the table structure **and** every row inside it.

In production systems, `DROP TABLE` is irreversible without a verified backup — never run it casually.
