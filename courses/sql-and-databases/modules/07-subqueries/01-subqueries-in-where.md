# Subqueries in WHERE

A **subquery** is a `SELECT` wrapped in parentheses inside another query:

- **Scalar subquery** (returns 1 row, 1 column) — can be compared directly with `>`, `=`, `<`:
  ```sql
  SELECT name, price
  FROM items
  WHERE price > (SELECT AVG(price) FROM items);
  ```
- **List subquery** (returns 1 column, many rows) — pair with `IN`:
  ```sql
  SELECT name
  FROM items
  WHERE id IN (SELECT DISTINCT item_id FROM sales);
  ```
