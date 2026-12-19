# EXISTS and NOT EXISTS

`EXISTS (subquery)` tests whether a correlated subquery finds **at least one matching row** (it does not care which columns the inner query selects, so `SELECT 1` is standard):

```sql
SELECT d.name
FROM departments AS d
WHERE EXISTS (
    SELECT 1 FROM items AS i WHERE i.department_id = d.id
);
```

`NOT EXISTS` finds rows with **no** matching partner — and unlike `NOT IN`, `NOT EXISTS` handles `NULL`s safely without ever silently returning zero rows!
