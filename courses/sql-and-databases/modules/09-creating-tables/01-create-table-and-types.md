# CREATE TABLE and SQLite Types

`CREATE TABLE` defines a new table's columns and storage types:

```sql
CREATE TABLE suppliers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    phone TEXT
);
```

## SQLite Type Affinity vs MySQL Types

> **Dialect note:** MySQL has dozens of strict types (`INT`, `VARCHAR(100)`, `DECIMAL(10,2)`, `DATE`). SQLite uses five storage classes (`NULL`, `INTEGER`, `REAL`, `TEXT`, `BLOB`) with **type affinity**: declaring `INTEGER`, `REAL`, or `TEXT` is clean, honest SQLite, and `INTEGER PRIMARY KEY` acts as SQLite's auto-incrementing row ID.
