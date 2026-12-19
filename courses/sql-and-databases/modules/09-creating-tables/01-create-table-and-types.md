# CREATE TABLE and SQLite Types

**`CREATE TABLE name (col TYPE [constraints], ...);`** defines a new table's schema. SQLite uses a compact set of native storage classes:
- **`INTEGER`** — whole numbers (`id`, `stock`, `qty`).
- **`REAL`** — floating-point numbers (`price`, `percent`).
- **`TEXT`** — UTF-8 strings and ISO dates (`name`, `'2026-01-15'`).
- **`NULL`** — missing value.

*(Dialect note: MySQL uses `INT`, `VARCHAR(n)`, and `DECIMAL(10, 2)`; in SQLite, `INTEGER`, `TEXT`, and `REAL` map cleanly onto native storage.)*

<!-- page -->

## Worked Table Creation & Exact Result Table

```sql
CREATE TABLE suppliers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    phone TEXT
);

INSERT INTO suppliers (id, name, phone) VALUES
    (1, 'MedSupply Co', '555-0101'),
    (2, 'CareDepot', '555-0102');

SELECT id, name, phone FROM suppliers ORDER BY id;
```

| id |     name     |  phone   |
|----|--------------|----------|
|  1 | MedSupply Co | 555-0101 |
|  2 | CareDepot    | 555-0102 |

<!-- page -->

## Type & Naming Traps

**Watch out:**
- **Storing money as floats in production vs learning:** `REAL` is convenient for learning queries (rounded with `printf('%.2f', ...)`), whereas production accounting systems often store cents as `INTEGER` (or `DECIMAL` in PostgreSQL/MySQL) to avoid binary floating-point rounding drift.
- **Creating a table that already exists:** Running `CREATE TABLE suppliers ...` twice raises `table suppliers already exists`.

## Key Points
- `CREATE TABLE` defines column names, types, and constraints.
- SQLite's core native types are `INTEGER`, `REAL`, and `TEXT`.
