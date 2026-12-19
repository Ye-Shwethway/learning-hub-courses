# ORDER BY

Without `ORDER BY`, SQL gives **no guarantee** about the order of returned rows. Adding **`ORDER BY col1 [ASC|DESC], col2 [ASC|DESC]`** sorts the result table after `SELECT`:

- **`ASC`** (ascending, lowest first) is the default when you omit the direction.
- **`DESC`** sorts descending (highest first).
- Additional columns act as **tie-breakers** whenever earlier sort keys are equal.

<!-- page -->

## Worked Queries & Exact Result Tables

1. **Department 1 items sorted by `price DESC, name ASC`:**

```sql
SELECT name, printf('%.2f', price) AS price
FROM items
WHERE department_id = 1
ORDER BY price DESC, name ASC;
```

|       name        | price |
|-------------------|-------|
| Antiseptic Spray  | 6.00  |
| Gauze Pads        | 4.25  |
| Adhesive Bandages | 3.50  |

2. **Tie-breaking on `sales` (`qty DESC, id ASC`):**

```sql
SELECT id, qty FROM sales WHERE qty >= 3 ORDER BY qty DESC, id ASC;
```

| id | qty |
|----|-----|
|  7 |   5 |
|  6 |   4 |
|  1 |   3 |
| 10 |   3 |

Notice sales `id = 1` and `id = 10` tie at `qty = 3`, so the second sort key `id ASC` deterministically places `1` before `10`.

<!-- page -->

## Sorting Traps

**Watch out:**
- **`DESC` applies to ONE column only:** Writing `ORDER BY qty, id DESC` sorts `qty` **ascending** and only `id` descending! Specify `ASC` or `DESC` explicitly on each column.
- **Unordered queries are non-deterministic:** Never assume a table stays sorted by `id` without an explicit `ORDER BY`.

## Key Points
- `ORDER BY` defaults to `ASC` (smallest first); add `DESC` for largest first.
- Multi-column `ORDER BY a DESC, b ASC` resolves ties deterministically.
- `ORDER BY` runs after `SELECT`, so it can sort by `SELECT` aliases.
