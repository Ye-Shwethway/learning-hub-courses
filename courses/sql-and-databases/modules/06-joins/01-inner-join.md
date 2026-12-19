# INNER JOIN

An **`INNER JOIN`** combines rows from two tables wherever the **`ON`** condition matches. Any row on either side that has **no match** on the other side is **dropped** from the result.

```sql
SELECT items.name, departments.name
FROM items
INNER JOIN departments ON items.department_id = departments.id;
```

*(Note: writing plain `JOIN` is shorthand for `INNER JOIN`.)*

<!-- page -->

## Worked Query & Exact Result Table (9 Matched Rows)

```sql
SELECT items.name AS item, departments.name AS department
FROM items
INNER JOIN departments ON items.department_id = departments.id
ORDER BY items.id;
```

|        item         | department  |
|---------------------|-------------|
| Adhesive Bandages   | First Aid   |
| Gauze Pads          | First Aid   |
| Antiseptic Spray    | First Aid   |
| Digital Thermometer | Diagnostics |
| Pulse Oximeter      | Diagnostics |
| Blood Pressure Cuff | Diagnostics |
| Hand Sanitiser      | Hygiene     |
| Nitrile Gloves      | Hygiene     |
| Face Masks          | Hygiene     |

Look closely at what is **missing** from those 9 rows:
- **`Mystery Sample Pack`** (`items.id = 10`, `department_id = NULL`) was **dropped** because `NULL` matches no `departments.id`.
- **`Mobility`** (`departments.id = 4`) was **dropped** because zero items have `department_id = 4`.

<!-- page -->

## Ambiguous Column Trap

**Watch out:**
- **Unqualified `name` or `id` in a join:** Both `items` and `departments` have columns named `id` and `name`. Writing `SELECT name FROM items INNER JOIN departments ...` fails with `ambiguous column name: name`. Always qualify shared column names (`items.name`, `departments.name`).

## Key Points
- `INNER JOIN ... ON left.fk = right.pk` keeps only rows with a match in both tables.
- Unmatched rows on either side (`Mystery Sample Pack` and `Mobility`) are excluded.
- Qualify column names with their table name (or alias) whenever both tables share a column name.
