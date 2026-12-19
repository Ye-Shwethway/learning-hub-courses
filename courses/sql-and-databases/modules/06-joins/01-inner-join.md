# INNER JOIN

An `INNER JOIN` combines rows from two tables whenever their join keys match:

```sql
SELECT items.name, departments.name
FROM items
INNER JOIN departments
  ON items.department_id = departments.id;
```

Only **matched** rows survive an `INNER JOIN`:
- `Mystery Sample Pack` (`department_id = NULL`) has no matching department, so it is dropped.
- `Mobility` (`id = 4`) has no items pointing to it, so it is dropped too.
