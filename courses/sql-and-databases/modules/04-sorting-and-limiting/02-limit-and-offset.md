# LIMIT and OFFSET

**`LIMIT n`** caps the result table to at most `n` rows — the very last step in SQL's logical execution order.
Pairing it with **`OFFSET k`** skips the first `k` rows and returns the next `n`, enabling page-by-page browsing:
- Page 1: `LIMIT 3 OFFSET 0` (rows 1–3)
- Page 2: `LIMIT 3 OFFSET 3` (rows 4–6)

<!-- page -->

## Worked Queries & Exact Result Tables

1. **Top 3 most expensive items:**

```sql
SELECT name, printf('%.2f', price) AS price
FROM items
ORDER BY price DESC
LIMIT 3;
```

|       name       | price |
|------------------|-------|
| Nitrile Gloves   | 9.50  |
| Face Masks       | 7.00  |
| Antiseptic Spray | 6.00  |

2. **Page 2 of `items` (3 rows per page, ordered by `id ASC`):**

```sql
SELECT id, name FROM items ORDER BY id ASC LIMIT 3 OFFSET 3;
```

| id |        name         |
|----|---------------------|
|  4 | Digital Thermometer |
|  5 | Pulse Oximeter      |
|  6 | Blood Pressure Cuff |

<!-- page -->

## Why `LIMIT` Without `ORDER BY` Is Arbitrary

**Watch out:**
- **`LIMIT` without `ORDER BY`:** Running `SELECT id, name FROM items LIMIT 3;` returns 3 arbitrary rows from whatever storage order SQLite happens to scan:

| id |       name        |
|----|-------------------|
|  1 | Adhesive Bandages |
|  2 | Gauze Pads        |
|  3 | Antiseptic Spray  |

Those are NOT the top 3 by price, nor guaranteed to stay the same after updates or index changes! Always pair `LIMIT` (and especially `LIMIT ... OFFSET ...`) with a deterministic `ORDER BY` (including a unique tie-breaker like `id ASC`).

## Key Points
- `LIMIT n` keeps at most `n` rows; `OFFSET k` skips the first `k` rows.
- Always precede `LIMIT` / `OFFSET` with a deterministic `ORDER BY` so "first N" and page boundaries are well-defined.
