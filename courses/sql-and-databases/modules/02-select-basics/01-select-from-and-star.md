# SELECT, FROM, and Star

Every read query starts with two core clauses:
- **`FROM table_name`** — names the source table.
- **`SELECT col1, col2`** — chooses which columns to return in the result table (or `SELECT *` to return every column in table definition order).

<!-- page -->

## Worked Query & Exact Result Table

Selecting only `name` and `stock` from `items` (shown for the first 4 rows):

```sql
SELECT name, stock FROM items WHERE id <= 4 ORDER BY id;
```

|        name         | stock |
|---------------------|-------|
| Adhesive Bandages   |    40 |
| Gauze Pads          |    25 |
| Antiseptic Spray    |    15 |
| Digital Thermometer |    12 |

If you instead write `SELECT * FROM departments;`, SQLite returns both `id` and `name` for all 4 rows.

<!-- page -->

## Row Order & `SELECT *` Traps

**Watch out:**
- **Row order is not guaranteed without `ORDER BY`:** Even if SQLite happens to print rows in insertion order on a small table, SQL treats a table as an unordered set. Add `ORDER BY` whenever order matters!
- **`SELECT *` in production queries:** `SELECT *` is handy for quick exploration, yet listing explicit column names keeps your output stable even if new columns are later added to the table.

## Key Points
- `SELECT col1, col2 FROM table;` returns only the columns you ask for.
- `SELECT *` returns all columns in the table's schema order.
- Never rely on implicit row order when `ORDER BY` is absent.
