# Constraints

Constraints are rules enforced by the database engine itself so bad data **cannot enter** your tables:

| Constraint | What It Refuses |
|---|---|
| `PRIMARY KEY` | Duplicate or `NULL` row IDs |
| `NOT NULL` | Missing (`NULL`) values |
| `UNIQUE` | Duplicate values in that column |
| `DEFAULT val` | Supplies `val` when a column is omitted on `INSERT` |
| `CHECK (cond)` | Any row where `cond` is false (e.g., `CHECK (price > 0)`) |
| `REFERENCES parent(id)` | Foreign key pointing to a non-existent parent row (requires `PRAGMA foreign_keys = ON;`) |

In these exercises, the grader intentionally attempts **forbidden inserts** against your table — passing requires SQLite to **refuse** every bad row while still letting valid rows land!
