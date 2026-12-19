# LEFT JOIN

A `LEFT JOIN` keeps **every row from the left table**, even when no row matches in the right table. Unmatched right-side columns appear as `NULL`:

```sql
SELECT i.name, d.name
FROM items AS i
LEFT JOIN departments AS d ON i.department_id = d.id;
```

## Finding Orphan Rows With `LEFT JOIN ... IS NULL`

A classic SQL pattern finds parent rows that have **zero** children:

```sql
SELECT d.name
FROM departments AS d
LEFT JOIN items AS i ON i.department_id = d.id
WHERE i.id IS NULL;
```

That returns `'Mobility'` — the one department with no items!
