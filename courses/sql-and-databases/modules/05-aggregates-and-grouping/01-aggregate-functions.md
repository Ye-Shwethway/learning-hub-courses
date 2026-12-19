# Aggregate Functions

Aggregate functions collapse many rows into a single summary value:
- `COUNT(*)` counts **every row**, even if some columns are `NULL`.
- `COUNT(column)` counts only rows where `column` is **not `NULL`**.
- `SUM(col)`, `AVG(col)`, `MIN(col)`, `MAX(col)` summarise numeric values (ignoring `NULL`s).

In our `items` table of 10 rows, `Mystery Sample Pack` has `department_id = NULL`, so `COUNT(*)` is `10` while `COUNT(department_id)` is `9`.
