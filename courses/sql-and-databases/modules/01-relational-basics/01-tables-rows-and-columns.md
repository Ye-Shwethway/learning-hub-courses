# Tables, Rows, and Columns

A **relational database** stores structured data in **tables** — grids made of:
- **Columns (fields):** named attributes with a consistent meaning (for example `id`, `name`, `price`, `stock`).
- **Rows (records):** each horizontal row represents one individual entity (one item, one department, or one sale).

Every SQL query returns a **result table** — even a table-free `SELECT` that returns literal constants!

<!-- page -->

## Worked Query & Exact Result Table

A `SELECT` statement can evaluate literal values directly without reading any table:

```sql
SELECT 'Clinic Shop' AS shop, 3 AS departments;
```

Exact result from SQLite:

|    shop     | departments |
|-------------|-------------|
| Clinic Shop |           3 |

When querying a real table like `departments`, each row is one department record:

```sql
SELECT id, name FROM departments ORDER BY id;
```

| id |    name     |
|----|-------------|
|  1 | First Aid   |
|  2 | Diagnostics |
|  3 | Hygiene     |
|  4 | Mobility    |

<!-- page -->

## Quoting & Output Traps

**Watch out:**
- **Unquoted text:** Writing `SELECT Clinic Shop;` fails with a syntax error because SQL treats unquoted words as column or table names. Wrap text literals in single quotes: `'Clinic Shop'`.
- **SQLite CLI formatting:** When our runner executes your query directly with `sqlite3`, default output separates columns with `|` (`Clinic Shop|3`) and omits headers unless `.headers on` is set.

## Key Points
- A relational table stores one entity per **row** and one attribute per **column**.
- Every SQL `SELECT` produces a tabular result, even on table-free literal expressions.
- Always wrap string values in single quotes (`'...'`).
