# GROUP BY

An aggregate without `GROUP BY` collapses the whole table into 1 row. Adding **`GROUP BY col`** splits the surviving rows into one bucket per distinct value of `col`, then computes the aggregates **inside each bucket**, producing **one output row per group**.

<!-- page -->

## Worked Trace: Row-by-Row Collapse (`items` → Groups)

**Step 1 — Input rows after `WHERE department_id IS NOT NULL` (9 rows):**

| department_id |        name         | stock |
|---------------|---------------------|-------|
|             1 | Adhesive Bandages   |    40 |
|             1 | Gauze Pads          |    25 |
|             1 | Antiseptic Spray    |    15 |
|             2 | Digital Thermometer |    12 |
|             2 | Pulse Oximeter      |     8 |
|             2 | Blood Pressure Cuff |     5 |
|             3 | Hand Sanitiser      |    30 |
|             3 | Nitrile Gloves      |    20 |
|             3 | Face Masks          |     0 |

**Step 2 — `GROUP BY department_id` collapses each bucket into 1 summary row:**
- Bucket `1`: `40 + 25 + 15 = 80` stock across `3` items.
- Bucket `2`: `12 + 8 + 5 = 25` stock across `3` items.
- Bucket `3`: `30 + 20 + 0 = 50` stock across `3` items.

```sql
SELECT department_id, COUNT(*) AS item_count, SUM(stock) AS total_stock
FROM items
WHERE department_id IS NOT NULL
GROUP BY department_id
ORDER BY department_id;
```

| department_id | item_count | total_stock |
|---------------|------------|-------------|
|             1 |          3 |          80 |
|             2 |          3 |          25 |
|             3 |          3 |          50 |

<!-- page -->

## Unaggregated Column Trap

**Watch out:**
- **Selecting a column that is neither in `GROUP BY` nor inside an aggregate:** Writing `SELECT department_id, name, SUM(stock) FROM items GROUP BY department_id;` is an error in PostgreSQL and strict MySQL; SQLite runs it but returns an **arbitrary** item's `name` from each bucket! Every column in `SELECT` should either appear in `GROUP BY` or be wrapped in an aggregate (`COUNT`, `SUM`, `AVG`, `MIN`, `MAX`).

## Key Points
- `GROUP BY col` partitions rows into buckets and outputs one summary row per bucket.
- `WHERE` filters individual rows *before* `GROUP BY` builds the buckets.
- Every non-aggregated column in `SELECT` should be listed in `GROUP BY`.
