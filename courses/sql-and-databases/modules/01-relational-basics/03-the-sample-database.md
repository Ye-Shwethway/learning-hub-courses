# The Sample Database

Throughout Modules 01–11 (and parts of Module 12), every query runs against the **Clinic Shop** database — three linked tables:

1. **`departments (id, name)`** — 4 rows (`1 First Aid`, `2 Diagnostics`, `3 Hygiene`, `4 Mobility`). Note that `Mobility` has **zero** items!
2. **`items (id, name, department_id, price, stock)`** — 10 rows. Notice item `9` (`Face Masks`) has `stock = 0`, and item `10` (`Mystery Sample Pack`) has `department_id = NULL`.
3. **`sales (id, item_id, qty, sold_on)`** — 10 rows. Notice `sales` stores `item_id`, **not** `department_id`: to find a sale's department, follow `sales.item_id → items.id`, then `items.department_id → departments.id`.

<!-- page -->

## Worked Peek at the Sample Tables

First 5 rows of `items`:

```sql
SELECT id, name, department_id, price, stock FROM items ORDER BY id LIMIT 5;
```

| id |        name         | department_id | price | stock |
|----|---------------------|---------------|-------|-------|
|  1 | Adhesive Bandages   |             1 |   3.5 |    40 |
|  2 | Gauze Pads          |             1 |  4.25 |    25 |
|  3 | Antiseptic Spray    |             1 |   6.0 |    15 |
|  4 | Digital Thermometer |             2 |  14.5 |    12 |
|  5 | Pulse Oximeter      |             2 |  29.0 |     8 |

First 4 rows of `sales`:

```sql
SELECT id, item_id, qty, sold_on FROM sales ORDER BY id LIMIT 4;
```

| id | item_id | qty |  sold_on   |
|----|---------|-----|------------|
|  1 |       1 |   3 | 2026-01-05 |
|  2 |       4 |   1 | 2026-01-06 |
|  3 |       7 |   2 | 2026-01-06 |
|  4 |       1 |   2 | 2026-01-08 |

Trace sale `id = 2`: `item_id = 4` → `items.id = 4` (`Digital Thermometer`, `department_id = 2`) → `departments.id = 2` (`Diagnostics`).

<!-- page -->

## Navigating Multi-Hop Relationships

**Watch out:**
- **Assuming `sales` has a `department_id` column:** Trying to select `sales.department_id` raises `no such column`. Always check the schema and follow the foreign-key chain `sales → items → departments`.
- **Unordered tables:** When `ORDER BY` is omitted, SQL does not guarantee any particular row order.

## Key Points
- The Clinic Shop database has three tables: `departments` (4 rows), `items` (10 rows), and `sales` (10 rows).
- Two intentional edge cases live in the data: `Mystery Sample Pack` (`department_id = NULL`) and `Mobility` (a department with 0 items).
- `sales` reaches `departments` via `items` (`sales.item_id → items.id`, `items.department_id → departments.id`).
