# SELECT, FROM, and Star

Every read query starts with two core clauses:
- `SELECT` chooses **which columns** (or expressions) to return.
- `FROM` names **which table** supplies the rows.

```sql
SELECT name, stock
FROM items;
```

While `SELECT *` is convenient for quick exploration, naming your columns explicitly is safer in real code: your query returns only what you need, in the exact column order you expect, even if someone later adds new columns to the table.
