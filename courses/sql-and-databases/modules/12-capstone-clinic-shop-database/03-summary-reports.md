# Month-End Summary Reports

Month-end reporting combines everything in this course — **3-table joins, `GROUP BY`, `HAVING`, and derived tables in `FROM`** — obeying SQL's full logical execution order:

```text
FROM / JOIN  →  WHERE  →  GROUP BY  →  HAVING  →  SELECT  →  ORDER BY  →  LIMIT
```

<!-- page -->

## Worked Summary Reports & Exact Result Tables

1. **Department revenue report (`HAVING SUM(s.qty * i.price) >= 50.00`):**

```sql
SELECT d.name AS department, COUNT(s.id) AS sale_count, printf('%.2f', SUM(s.qty * i.price)) AS revenue
FROM sales AS s
INNER JOIN items AS i ON s.item_id = i.id
INNER JOIN departments AS d ON i.department_id = d.id
GROUP BY d.name
HAVING SUM(s.qty * i.price) >= 50.00
ORDER BY SUM(s.qty * i.price) DESC;
```

| department  | sale_count | revenue |
|-------------|------------|---------|
| Diagnostics |          4 | 114.50  |
| Hygiene     |          3 | 63.00   |

2. **Above-average sellers (joining `items` to a derived `sales` totals table; average across the 7 sold items is `24 / 7 = 3.43`):**

```sql
SELECT i.name, t.total_qty
FROM items AS i
INNER JOIN (SELECT item_id, SUM(qty) AS total_qty FROM sales GROUP BY item_id) AS t
    ON i.id = t.item_id
WHERE t.total_qty > (
    SELECT AVG(total_qty) FROM (SELECT SUM(qty) AS total_qty FROM sales GROUP BY item_id)
)
ORDER BY t.total_qty DESC, i.name ASC;
```

|       name        | total_qty |
|-------------------|-----------|
| Adhesive Bandages |         5 |
| Gauze Pads        |         5 |
| Hand Sanitiser    |         5 |
| Nitrile Gloves    |         4 |

<!-- page -->

## Reporting Traps

**Watch out:**
- **Putting `SUM(...) >= 50.00` in `WHERE` instead of `HAVING`:** `WHERE` runs before `GROUP BY`, so aggregate conditions always belong in `HAVING`.
- **Averaging raw `sales.qty` instead of per-item `SUM(qty)`:** The average single sale is `24 / 10 = 2.40`, whereas the average *total quantity per sold item* is `24 / 7 = 3.43` — compute per-item totals in a derived table first!

## Key Points
- SQL evaluates `FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT`.
- Combine joins with `GROUP BY` and `HAVING` for department-level summaries.
- Use derived tables in `FROM` when a report compares grouped totals against an aggregate of those totals.
