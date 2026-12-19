# Aliases, Expressions, and DISTINCT

The `SELECT` list can compute new values on the fly using arithmetic expressions and rename output columns with **`AS alias`**:

```sql
SELECT name, price * stock AS stock_value FROM items;
```

Adding **`DISTINCT`** after `SELECT` removes duplicate rows across the **entire selected column list** — `SELECT DISTINCT a, b` deduplicates `(a, b)` pairs, not `a` alone.

<!-- page -->

## Worked Queries & Exact Result Tables

1. **Computed expression with alias** (3 sample items):

```sql
SELECT name, printf('%.2f', price * stock) AS stock_value
FROM items
WHERE id IN (1, 5, 9)
ORDER BY id;
```

|       name        | stock_value |
|-------------------|-------------|
| Adhesive Bandages | 140.00      |
| Pulse Oximeter    | 232.00      |
| Face Masks        | 0.00        |

2. **`DISTINCT` with `NULL` present:**

```sql
SELECT DISTINCT department_id FROM items ORDER BY department_id;
```

| department_id |
|---------------|
|               |
|             1 |
|             2 |
|             3 |

Notice `NULL` appears once as its own distinct group, giving **4 rows** (`NULL, 1, 2, 3`).

<!-- page -->

## Why Aliases Work in `ORDER BY` but Not `WHERE`

**Watch out:**
- **Using a `SELECT` alias in `WHERE`:** SQL evaluates clauses in logical order **`FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT`**. Because `WHERE` runs *before* `SELECT`, writing `WHERE stock_value > 100` fails (`no such column: stock_value`)! Repeat the expression in `WHERE` (`WHERE price * stock > 100`), while `ORDER BY stock_value DESC` works because `ORDER BY` runs *after* `SELECT`.
- **`DISTINCT` does not modify the table:** It only deduplicates the query's output rows.

## Key Points
- Use `expr AS alias` to compute derived columns with readable names.
- `SELECT DISTINCT col1, col2` deduplicates whole output rows, treating `NULL` as one distinct value.
- A `SELECT` alias is visible in `ORDER BY` (runs after `SELECT`), not in `WHERE` (runs before `SELECT`).
