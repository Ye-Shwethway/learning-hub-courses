# Everyday Register Queries

Real shop operations rely on three everyday query patterns against the Clinic Shop database (`departments`, `items`, `sales`):
1. **Top-N valuation:** computed expression (`price * stock AS stock_value`) + `ORDER BY stock_value DESC LIMIT 3`.
2. **Enriched line-item sales:** 3-table join (`sales → items → departments`) + `WHERE s.qty >= 3`.
3. **Low-stock alerts:** compound `WHERE stock <= 10 AND department_id IS NOT NULL`.

<!-- page -->

## Worked Everyday Queries & Exact Result Tables

1. **Top 3 items by inventory value** (note: `ORDER BY price * stock DESC` sorts numerically; here `stock_value` is a numeric expression):

```sql
SELECT name, printf('%.2f', price * stock) AS stock_value
FROM items
ORDER BY price * stock DESC
LIMIT 3;
```

|        name         | stock_value |
|---------------------|-------------|
| Pulse Oximeter      | 232.00      |
| Blood Pressure Cuff | 210.00      |
| Nitrile Gloves      | 190.00      |

2. **Bulk sales (`s.qty >= 3`) built clause by clause (`FROM → JOIN → WHERE → SELECT → ORDER BY`):**

```sql
SELECT s.id, i.name, d.name AS department, printf('%.2f', s.qty * i.price) AS line_total
FROM sales AS s
INNER JOIN items AS i ON s.item_id = i.id
INNER JOIN departments AS d ON i.department_id = d.id
WHERE s.qty >= 3
ORDER BY s.id;
```

| id |       name        | department | line_total |
|----|-------------------|------------|------------|
|  1 | Adhesive Bandages | First Aid  | 10.50      |
|  6 | Nitrile Gloves    | Hygiene    | 38.00      |
|  7 | Gauze Pads        | First Aid  | 21.25      |
| 10 | Hand Sanitiser    | Hygiene    | 15.00      |

<!-- page -->

## Everyday Query Traps

**Watch out:**
- **Sorting on a formatted string (`printf(...)`) instead of the numeric expression:** `printf('%.2f', price * stock)` turns numbers into text where `'90.00' > '232.00'` alphabetically! Always sort on the raw numeric expression `price * stock DESC` (not the formatted text string).
- **Forgetting `department_id IS NOT NULL` on low-stock alerts:** `Mystery Sample Pack` has `stock = 10` and `department_id = NULL`, so omit that filter and it sneaks into department restock lists!

## Key Points
- Build multi-clause queries in logical order: `FROM/JOIN` → `WHERE` → `SELECT` → `ORDER BY` → `LIMIT`.
- Always sort by numeric expressions rather than string-formatted columns.
