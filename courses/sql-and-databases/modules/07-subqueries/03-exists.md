# EXISTS and NOT EXISTS

**`EXISTS (subquery)`** checks whether a correlated subquery returns **at least one row** — it returns `TRUE` as soon as it finds the first match and ignores the actual columns selected (which is why `SELECT 1` is idiomatic).

**`NOT EXISTS`** returns `TRUE` when the correlated subquery returns **zero rows** — and unlike `NOT IN`, it is **completely immune to `NULL` values!**

<!-- page -->

## Worked Contrast: `EXISTS` vs `IN` (Same Answer, Different Mechanism)

**1. Using `EXISTS` (stops scanning `items` on the very first match per department):**

```sql
SELECT d.name
FROM departments AS d
WHERE EXISTS (SELECT 1 FROM items AS i WHERE i.department_id = d.id)
ORDER BY d.id;
```

|    name     |
|-------------|
| First Aid   |
| Diagnostics |
| Hygiene     |

**2. Using `IN` (materializes the full list of `department_id`s first, and needs `IS NOT NULL` for safety):**

```sql
SELECT name
FROM departments
WHERE id IN (SELECT department_id FROM items WHERE department_id IS NOT NULL)
ORDER BY id;
```

|    name     |
|-------------|
| First Aid   |
| Diagnostics |
| Hygiene     |

**3. Finding all 3 unsold items safely with `NOT EXISTS`:**

```sql
SELECT i.name
FROM items AS i
WHERE NOT EXISTS (SELECT 1 FROM sales AS s WHERE s.item_id = i.id)
ORDER BY i.id;
```

|        name         |
|---------------------|
| Antiseptic Spray    |
| Face Masks          |
| Mystery Sample Pack |

<!-- page -->

## Correlated Subquery Trap

**Watch out:**
- **Forgetting the correlation link (`WHERE i.department_id = d.id`):** If you omit the link to the outer alias `d`, `EXISTS (SELECT 1 FROM items)` is `TRUE` for **every** department (including `Mobility`!) because `items` is non-empty!

## Key Points
- `EXISTS` returns `TRUE` if the correlated subquery matches at least one row, short-circuiting immediately.
- `NOT EXISTS` finds rows with zero matches and never breaks on `NULL`s the way `NOT IN` does.
