# Why Indexes Matter

When you run `SELECT * FROM sales WHERE sold_on = '2026-01-10';` and there is **no index** on `sold_on`, SQLite has no choice but to perform a **full table scan (`SCAN`)**: it reads every single row from first to last to check `sold_on`.

An **index** is a sorted lookup structure (a B-tree, like the index at the back of a textbook) that maps column values directly to row locations:

| Strategy (100,000-row table) | Rows examined | Write cost on `INSERT` / `UPDATE` |
| --- | --- | --- |
| No index (`SCAN`) | **100,000** (every row) | Fast (table only) |
| B-tree index (`SEARCH`) | **~17 tree checks + ~3 matching rows** | Slightly slower (must also update the index) |

<!-- page -->

## Worked Plan & Result Trace: Full Table Scan Without an Index

```sql
SELECT id, item_id, qty, sold_on FROM sales WHERE sold_on = '2026-01-10';
```

Exact result from SQLite:

| id | item_id | qty |  sold_on   |
|----|---------|-----|------------|
|  5 |       5 |   1 | 2026-01-10 |

Checking the query plan with `EXPLAIN QUERY PLAN`:

```text
QUERY PLAN
`--SCAN sales
```

`SCAN sales` confirms SQLite read every row in `sales` to find that single matching row.

<!-- page -->

## The Write-Cost Trade-Off

**Watch out:**
- **Indexes are not free:** Every index you add consumes extra disk/memory space AND slows down **every `INSERT`, `UPDATE`, and `DELETE`** on that table, because SQLite must update the table *and* keep every index sorted!
- **Over-indexing tiny or rarely-filtered tables:** Indexing a 4-row table like `departments` (or a column never used in `WHERE` / `JOIN` / `ORDER BY`) adds write overhead while gaining zero read speedup.

## Key Points
- Without an index, `WHERE col = val` performs a full table `SCAN` reading every row.
- An index turns full scans into fast B-tree `SEARCH` lookups, at the cost of extra space and slower writes.
- Index columns frequently used in `WHERE`, `JOIN ON`, and `ORDER BY` on large tables.
