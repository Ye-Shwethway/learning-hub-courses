# Table Aliases and Join Conditions

Typing full table names like `departments.name` everywhere gets noisy fast. Short **table aliases** (`items AS i`, `departments AS d`, `sales AS s`) make joins concise and readable. Once you give a table an alias in `FROM` or `JOIN`, use that alias consistently across `SELECT`, `ON`, and `WHERE`.

<!-- page -->

## Worked Query & Exact Result Table

Joining `sales AS s` to `items AS i` to compute each sale's `line_total`:

```sql
SELECT s.id, i.name, printf('%.2f', s.qty * i.price) AS line_total
FROM sales AS s
INNER JOIN items AS i ON s.item_id = i.id
WHERE s.id <= 4
ORDER BY s.id;
```

| id |        name         | line_total |
|----|---------------------|------------|
|  1 | Adhesive Bandages   | 10.50      |
|  2 | Digital Thermometer | 14.50      |
|  3 | Hand Sanitiser      | 10.00      |
|  4 | Adhesive Bandages   | 7.00       |

<!-- page -->

## The Missing-`ON` Cross-Join Explosion

**Watch out:**
- **Joining without an `ON` condition:** If you join `items` (10 rows) with `departments` (4 rows) and forget `ON`, SQL pairs **every** item with **every** department (a Cartesian product / `CROSS JOIN`), producing **`10 × 4 = 40` rows**!

```sql
SELECT COUNT(*) AS cross_join_rows FROM items CROSS JOIN departments;
```

| cross_join_rows |
|-----------------|
|              40 |

On two 10,000-row tables, a missing `ON` explodes into **100,000,000 rows**!

## Key Points
- Use concise aliases (`items AS i`, `departments AS d`, `sales AS s`) to qualify columns cleanly.
- Every `INNER JOIN` needs an explicit `ON` condition; omitting it creates a Cartesian cross join (`rows_A × rows_B`).
