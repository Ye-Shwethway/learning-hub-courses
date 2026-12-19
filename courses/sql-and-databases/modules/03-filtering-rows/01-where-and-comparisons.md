# WHERE and Comparisons

The **`WHERE`** clause filters individual rows before they ever reach `SELECT`. Standard comparison operators are `=`, `!=` (or `<>`), `<`, `<=`, `>`, and `>=`.

### SQL's Logical Execution Order

Every SQL query is evaluated in this exact logical sequence (even though you *write* `SELECT` first!):

```text
1. FROM     -> load rows from the table(s)
2. WHERE    -> keep only rows matching the row filter
3. GROUP BY -> collapse surviving rows into groups
4. HAVING   -> keep only groups matching the group filter
5. SELECT   -> compute output columns & aliases
6. ORDER BY -> sort the result rows
7. LIMIT    -> keep only the first N rows
```

Notice why `WHERE` runs at step 2 while `SELECT` runs at step 5: **`SELECT` aliases do not exist yet during `WHERE`**, whereas `ORDER BY` (step 6) can freely sort by any `SELECT` alias!

<!-- page -->

## Worked Queries & Exact Result Tables

1. **Numeric filter (`price >= 10.00`):**

```sql
SELECT name, printf('%.2f', price) AS price
FROM items
WHERE price >= 10.00
ORDER BY price;
```

|        name         | price |
|---------------------|-------|
| Digital Thermometer | 14.50 |
| Pulse Oximeter      | 29.00 |
| Blood Pressure Cuff | 42.00 |

2. **ISO date text filter (`sold_on >= '2026-01-12'`):**

```sql
SELECT id, item_id, sold_on
FROM sales
WHERE sold_on >= '2026-01-12'
ORDER BY id;
```

| id | item_id |  sold_on   |
|----|---------|------------|
|  7 |       2 | 2026-01-12 |
|  8 |       6 | 2026-01-15 |
|  9 |       4 | 2026-01-18 |
| 10 |       7 | 2026-01-20 |

Because `'YYYY-MM-DD'` puts the largest unit first and zero-pads month and day, alphabetical order matches chronological order!

<!-- page -->

## Comparison Traps

**Watch out:**
- **Non-ISO date formats:** Comparing `'12/01/2026' >= '06/02/2026'` alphabetically gives the wrong chronological answer. Always store dates as `'YYYY-MM-DD'`.
- **Using `==` instead of `=`:** Standard SQL uses a single `=` for equality (SQLite accepts `==`, yet PostgreSQL and MySQL reject it).

## Key Points
- SQL evaluates `FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT`.
- `WHERE` filters individual rows using `=`, `!=`, `<`, `<=`, `>`, `>=`.
- Zero-padded `'YYYY-MM-DD'` strings compare chronologically with standard `<` / `>=`.
