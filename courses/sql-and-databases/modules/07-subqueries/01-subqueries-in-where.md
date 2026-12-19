# Subqueries in WHERE

A **subquery** is a `SELECT` nested inside parentheses inside another query. In `WHERE`, two forms are everyday workhorses:
- **Scalar subquery:** returns **1 row × 1 column** (e.g. `AVG(price)`), used with `=`, `>`, `<`.
- **List subquery:** returns **many rows × 1 column**, used with **`IN (...)`**.

<!-- page -->

## Worked Two-Step Trace: Scalar & List Subqueries

**Step 1 — Evaluate the inner scalar subquery first:**

```sql
SELECT printf('%.3f', AVG(price)) AS avg_price FROM items;
```

| avg_price |
|-----------|
| 12.275    |

**Step 2 — Plug `12.275` into the outer query `WHERE price > 12.275`:**

```sql
SELECT name, printf('%.2f', price) AS price
FROM items
WHERE price > (SELECT AVG(price) FROM items)
ORDER BY price;
```

|        name         | price |
|---------------------|-------|
| Digital Thermometer | 14.50 |
| Pulse Oximeter      | 29.00 |
| Blood Pressure Cuff | 42.00 |

**List subquery with `IN` (all 7 items that appear in `sales`):**

```sql
SELECT id, name FROM items WHERE id IN (SELECT item_id FROM sales) ORDER BY id;
```

| id |        name         |
|----|---------------------|
|  1 | Adhesive Bandages   |
|  2 | Gauze Pads          |
|  4 | Digital Thermometer |
|  5 | Pulse Oximeter      |
|  6 | Blood Pressure Cuff |
|  7 | Hand Sanitiser      |
|  8 | Nitrile Gloves      |

<!-- page -->

## Subquery Traps in `WHERE`

**Watch out:**
- **`NOT IN` with a nullable subquery:** If a subquery like `SELECT department_id FROM items` contains even ONE `NULL`, `WHERE id NOT IN (...)` silently returns **0 rows**! Filter `WHERE col IS NOT NULL` inside the subquery, or use `NOT EXISTS` (Lesson 07-03).
- **Scalar subquery returning multiple rows:** Standard SQL errors if `price > (SELECT price FROM items)` returns more than 1 row.

## Key Points
- Read a `WHERE` subquery inside-out: evaluate the inner result first, then apply it to the outer filter.
- Use `=`, `>`, `<` with single-value scalar subqueries and `IN` with single-column list subqueries.
