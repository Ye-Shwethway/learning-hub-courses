# CREATE INDEX and Query Plans

Create an index with:

```sql
CREATE INDEX idx_sales_sold_on ON sales(sold_on);
```

Then ask SQLite **how** it plans to execute a query using `EXPLAIN QUERY PLAN`:

```sql
EXPLAIN QUERY PLAN
SELECT * FROM sales WHERE sold_on = '2026-01-10';
```

- **Before the index:** `SCAN sales`
- **After the index:** `SEARCH sales USING INDEX idx_sales_sold_on (sold_on=?)`

Seeing `SEARCH ... USING INDEX` in the query plan is direct proof that your index is actually being used!
