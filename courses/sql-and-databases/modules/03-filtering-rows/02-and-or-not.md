# AND, OR, and NOT

Combine conditions in `WHERE` with boolean logic:
- `AND` requires **both** conditions to be true.
- `OR` requires **at least one** condition to be true.
- `NOT` flips true to false.

## Precedence Matters!

`AND` binds tighter than `OR` (just like `*` binds tighter than `+`). Always use **parentheses** when mixing `AND` and `OR`:

```sql
-- Items in department 1 OR 2 that also cost under 15.00:
SELECT name, price
FROM items
WHERE (department_id = 1 OR department_id = 2)
  AND price < 15.00;
```

Without parentheses, `department_id = 1 OR department_id = 2 AND price < 15.00` would return *every* item in department 1 regardless of price!
