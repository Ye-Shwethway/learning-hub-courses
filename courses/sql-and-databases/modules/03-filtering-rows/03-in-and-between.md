# IN and BETWEEN

Two shorthand operators keep `WHERE` clauses readable and prevent `AND`/`OR` precedence mistakes:

- **`col IN (v1, v2, ...)`:** shorthand for `(col = v1 OR col = v2 OR ...)`.
- **`col BETWEEN low AND high`:** shorthand for `col >= low AND col <= high` — **both endpoints are inclusive!**

<!-- page -->

## Worked Queries & Exact Result Tables

1. **Combining `IN` and `BETWEEN` on `items`:**

```sql
SELECT name, department_id, printf('%.2f', price) AS price
FROM items
WHERE department_id IN (1, 3) AND price BETWEEN 4.00 AND 7.00
ORDER BY id;
```

|       name       | department_id | price |
|------------------|---------------|-------|
| Gauze Pads       |             1 | 4.25  |
| Antiseptic Spray |             1 | 6.00  |
| Hand Sanitiser   |             3 | 5.00  |
| Face Masks       |             3 | 7.00  |

Notice `Face Masks` at exactly `7.00` is **included** because `BETWEEN` is inclusive on both ends.

2. **Date range with `BETWEEN` on `sales`:**

```sql
SELECT id, sold_on
FROM sales
WHERE sold_on BETWEEN '2026-01-06' AND '2026-01-11'
ORDER BY id;
```

| id |  sold_on   |
|----|------------|
|  2 | 2026-01-06 |
|  3 | 2026-01-06 |
|  4 | 2026-01-08 |
|  5 | 2026-01-10 |
|  6 | 2026-01-11 |

<!-- page -->

## Range Traps

**Watch out:**
- **Reversed `BETWEEN` bounds:** Writing `price BETWEEN 7.00 AND 4.00` asks for `price >= 7.00 AND price <= 4.00`, which is impossible and silently returns **0 rows**! Always put the smaller bound first.
- **`BETWEEN` with timestamps:** On `'YYYY-MM-DD'` dates, `BETWEEN` is exact; if a column also holds times (`'2026-01-11 14:30:00'`), prefer `>= '2026-01-06' AND < '2026-01-12'`.

## Key Points
- `IN (a, b)` cleanly replaces chained `OR` equality checks without parentheses pitfalls.
- `BETWEEN low AND high` is **inclusive** of both `low` and `high`.
- Always write the smaller value first in `BETWEEN`.
