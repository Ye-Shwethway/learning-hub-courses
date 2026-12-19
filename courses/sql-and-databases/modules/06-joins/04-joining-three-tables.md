# Joining Three Tables

You can chain as many `JOIN` clauses as your schema needs. To report sales alongside both item names and department names, walk the foreign-key chain `sales -> items -> departments`:

```sql
SELECT s.id, i.name, d.name, s.qty
FROM sales AS s
INNER JOIN items AS i ON s.item_id = i.id
INNER JOIN departments AS d ON i.department_id = d.id;
```

Combine that three-table chain with `GROUP BY d.name` and `SUM(s.qty * i.price)` and you immediately get revenue by department!
