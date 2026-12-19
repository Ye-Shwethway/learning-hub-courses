# CREATE INDEX and Query Plans

You create an index with **`CREATE INDEX idx_name ON table(column);`** and verify that SQLite actually uses it with **`EXPLAIN QUERY PLAN <query>;`**.

In the query plan output:
- **`SCAN table`** means a full table scan (no index used).
- **`SEARCH table USING INDEX idx_name (...)`** confirms SQLite jumped directly to matching rows via the index!

<!-- page -->

## Worked Before/After Trace: `SCAN` → `SEARCH USING INDEX`

**Before creating the index:**

```sql
EXPLAIN QUERY PLAN SELECT * FROM sales WHERE sold_on = '2026-01-10';
```

```text
QUERY PLAN
`--SCAN sales
```

**After creating `idx_sales_sold_on`:**

```sql
CREATE INDEX idx_sales_sold_on ON sales(sold_on);
EXPLAIN QUERY PLAN SELECT * FROM sales WHERE sold_on = '2026-01-10';
```

```text
QUERY PLAN
`--SEARCH sales USING INDEX idx_sales_sold_on (sold_on=?)
```

The query returns the exact same row, now via indexed `SEARCH`:

| id | item_id | qty |  sold_on   |
|----|---------|-----|------------|
|  5 |       5 |   1 | 2026-01-10 |

<!-- page -->

## When Indexes Go Unused

**Watch out:**
- **Leading wildcard `LIKE '%2026'` or wrapping the column in a function:** Writing `WHERE LOWER(name) = 'gauze'` or `WHERE name LIKE '%Bandage%'` prevents a plain index on `name` from being used, falling back to `SCAN`! Always confirm with `EXPLAIN QUERY PLAN`.

## Key Points
- `CREATE INDEX idx_name ON table(col);` creates a B-tree index on `col`.
- `EXPLAIN QUERY PLAN` verifies whether SQLite performs a full `SCAN` or an indexed `SEARCH`.
