# Joining Three Tables

Because `sales` stores `item_id` (not `department_id`) and `items` stores `department_id`, linking sales to departments chains two joins in order: **`sales → items → departments`**.

```sql
SELECT d.name AS department, printf('%.2f', SUM(s.qty * i.price)) AS revenue
FROM sales AS s
INNER JOIN items AS i ON s.item_id = i.id
INNER JOIN departments AS d ON i.department_id = d.id
GROUP BY d.name
ORDER BY d.name;
```

<!-- page -->

## Worked Traces: 3-Table Revenue & the Join Fan-Out Trap

1. **Exact department revenue across all 3 tables:**

| department  | revenue |
|-------------|---------|
| Diagnostics | 114.50  |
| First Aid   | 38.75   |
| Hygiene     | 63.00   |

2. **Join fan-out trap (one-to-many multiplication):**
`Adhesive Bandages` has `stock = 40`, yet it appears in **2** rows of `sales` (`id = 1` and `id = 4`). Joining `items` to `sales` duplicates `Adhesive Bandages` into 2 rows — so summing `i.stock` after the join **doubles its stock from `40` to `80`!**

```sql
SELECT i.name, COUNT(*) AS joined_rows, SUM(i.stock) AS inflated_stock, i.stock AS real_stock
FROM items AS i
INNER JOIN sales AS s ON s.item_id = i.id
WHERE i.id IN (1, 4, 7)
GROUP BY i.id
ORDER BY i.id;
```

|        name         | joined_rows | inflated_stock | real_stock |
|---------------------|-------------|----------------|------------|
| Adhesive Bandages   |           2 |             80 |         40 |
| Digital Thermometer |           2 |             24 |         12 |
| Hand Sanitiser      |           2 |             60 |         30 |

Every item with 2 sales had its stock silently **doubled**!

<!-- page -->

## Guarding Against Join Fan-Out

**Watch out:**
- **Inflated `SUM` / `COUNT` after a one-to-many join:** Only aggregate columns belonging to the **most granular (child) table** (`s.qty * i.price` on `sales`), never parent totals like `i.stock`! When counting parent entities after a join, use **`COUNT(DISTINCT i.id)`** instead of `COUNT(*)`.

## Key Points
- Chain joins along foreign-key paths: `sales → items → departments`.
- One-to-many joins multiply parent rows (**fan-out**): a parent matching 3 child rows appears 3 times.
- Guard counts with `COUNT(DISTINCT parent.id)` and never `SUM` a parent attribute after joining to a child table.
