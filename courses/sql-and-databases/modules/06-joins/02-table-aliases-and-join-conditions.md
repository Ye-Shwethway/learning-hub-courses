# Table Aliases and Join Conditions

When both `items` and `departments` have columns named `id` and `name`, you must qualify which table each column comes from. Short **table aliases** (`i`, `d`, `s`) keep joins clean:

```sql
SELECT i.name, d.name, i.price
FROM items AS i
INNER JOIN departments AS d ON i.department_id = d.id
WHERE i.price < 6.00;
```

## Watch Out for Accidental Cross Joins!

If you write `FROM items, departments` (or `JOIN` without an `ON` condition), SQL pairs **every** item with **every** department (`10 * 4 = 40` rows) — a **cross join** (Cartesian product). Always write an explicit `JOIN ... ON ...` condition.
