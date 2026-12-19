# Subqueries in FROM

SQL forbids nesting one aggregate directly inside another — writing `SELECT MAX(AVG(price)) FROM items GROUP BY department_id;` is an error (`misuse of aggregate`).

The clean solution is a **derived table** (a subquery placed in `FROM (...) AS alias`):
1. The inner query computes the first-stage summary (e.g. `AVG(price) AS avg_price` per department).
2. The outer query treats that result table as a normal table and runs `MAX(avg_price)` or filters `WHERE total_qty >= 4`!

<!-- page -->

## Worked Queries & Exact Result Tables

1. **Filtering aggregated sales totals via a derived table:**

```sql
SELECT item_id, total_qty
FROM (
    SELECT item_id, SUM(qty) AS total_qty
    FROM sales
    GROUP BY item_id
) AS sub
WHERE total_qty >= 4
ORDER BY item_id;
```

| item_id | total_qty |
|---------|-----------|
|       1 |         5 |
|       2 |         5 |
|       7 |         5 |
|       8 |         4 |

2. **Two-stage aggregation (`MAX` of per-department `AVG(price)`):**

```sql
SELECT printf('%.2f', MAX(avg_price)) AS highest_dept_avg
FROM (
    SELECT department_id, AVG(price) AS avg_price
    FROM items
    WHERE department_id IS NOT NULL
    GROUP BY department_id
) AS dept_avgs;
```

| highest_dept_avg |
|------------------|
| 28.50            |

<!-- page -->

## Derived-Table Traps

**Watch out:**
- **Forgetting the alias (`AS sub`):** SQLite lets you omit the alias on a `FROM (...)` subquery, yet MySQL and PostgreSQL require it (`Every derived table must have its own alias`). Always name every derived table with `AS ...`!
- **Forgetting to alias inner aggregates:** Give inner aggregates clean names (`AS total_qty`, `AS avg_price`) so the outer query can reference them directly.

## Key Points
- A subquery in `FROM (...) AS alias` creates a temporary derived table for the outer query.
- Derived tables solve two-stage aggregations like `MAX(AVG(price))` that SQL forbids nesting directly.
