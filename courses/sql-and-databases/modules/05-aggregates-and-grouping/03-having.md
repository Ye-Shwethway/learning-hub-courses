# HAVING

Remember SQL's logical execution order:
`FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT`

- **`WHERE`** filters **individual rows before `GROUP BY`**.
- **`HAVING`** filters **grouped summary rows after `GROUP BY`**.

That means aggregate conditions like `AVG(price) > 6.00` or `SUM(qty) >= 5` MUST go in **`HAVING`**, never in `WHERE`!

<!-- page -->

## Worked Contrast: `WHERE` vs `HAVING` on the Same Table

Compare two queries that look similar yet answer completely different questions:

**1. `WHERE price > 6.00` (drops cheap items *before* averaging — `Hand Sanitiser $5.00` is excluded from dept 3!):**

```sql
SELECT department_id, COUNT(*) AS n, printf('%.2f', AVG(price)) AS avg_price
FROM items
WHERE department_id IS NOT NULL AND price > 6.00
GROUP BY department_id
ORDER BY department_id;
```

| department_id | n | avg_price |
|---------------|---|-----------|
|             2 | 3 | 28.50     |
|             3 | 2 | 8.25      |

**2. `HAVING AVG(price) > 6.00` (averages ALL items in each department first, then drops dept 1 whose average is `4.58`):**

```sql
SELECT department_id, COUNT(*) AS n, printf('%.2f', AVG(price)) AS avg_price
FROM items
WHERE department_id IS NOT NULL
GROUP BY department_id
HAVING AVG(price) > 6.00
ORDER BY department_id;
```

| department_id | n | avg_price |
|---------------|---|-----------|
|             2 | 3 | 28.50     |
|             3 | 3 | 7.17      |

Look at department `3`: with `WHERE`, `n = 2` and `avg_price = 8.25`; with `HAVING`, all `n = 3` items are averaged first giving `avg_price = 7.17`!

<!-- page -->

## `WHERE` vs `HAVING` Traps

**Watch out:**
- **Putting an aggregate in `WHERE`:** Running `SELECT department_id FROM items WHERE AVG(price) > 6.00 GROUP BY department_id;` immediately fails with **`Error: misuse of aggregate: AVG()`** because groups do not exist yet during `WHERE`!
- **Putting a plain row filter in `HAVING`:** Filter non-aggregate row conditions like `department_id IS NOT NULL` in `WHERE` so unneeded rows are discarded before grouping.

## Key Points
- `WHERE` filters individual rows before `GROUP BY`; `HAVING` filters groups after `GROUP BY`.
- Aggregate filters (`SUM(...)`, `AVG(...)`, `COUNT(...)`) belong in `HAVING`, never `WHERE`.
