# LEFT JOIN

An `INNER JOIN` dropped `Mystery Sample Pack` because its `department_id` is `NULL`. A **`LEFT JOIN`** keeps **every row from the left table**, filling unmatched right-table columns with **`NULL`**.

Pairing `LEFT JOIN` with `WHERE right.id IS NULL` is also the standard SQL pattern for finding rows with **zero** matches (an anti-join).

<!-- page -->

## Worked Traces: `LEFT JOIN`, Anti-Join & the `WHERE`-Collapse Trap

1. **`LEFT JOIN` keeps all 10 items — look at row 10 (`Mystery Sample Pack | NULL`):**

```sql
SELECT i.name AS item, d.name AS department
FROM items AS i
LEFT JOIN departments AS d ON i.department_id = d.id
ORDER BY i.id;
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
| Mystery Sample Pack |             |

2. **Finding departments with zero items (`WHERE i.id IS NULL`):**

```sql
SELECT d.name AS empty_department
FROM departments AS d
LEFT JOIN items AS i ON i.department_id = d.id
WHERE i.id IS NULL;
```

| empty_department |
|------------------|
| Mobility         |

3. **CLASSIC TRAP — `LEFT JOIN` + `WHERE` on the right table collapses back to `INNER JOIN`:**

```sql
-- WRONG if you wanted to keep all items: WHERE d.name = 'First Aid' drops every NULL row!
SELECT i.name AS item, d.name AS department
FROM items AS i
LEFT JOIN departments AS d ON i.department_id = d.id
WHERE d.name = 'First Aid'
ORDER BY i.id;
```

|       item        | department |
|-------------------|------------|
| Adhesive Bandages | First Aid  |
| Gauze Pads        | First Aid  |
| Antiseptic Spray  | First Aid  |

Moving `AND d.name = 'First Aid'` into **`ON`** preserves the left rows (shown for items 1, 4, 10):

```sql
SELECT i.name AS item, d.name AS department
FROM items AS i
LEFT JOIN departments AS d ON i.department_id = d.id AND d.name = 'First Aid'
WHERE i.id IN (1, 4, 10)
ORDER BY i.id;
```

|        item         | department |
|---------------------|------------|
| Adhesive Bandages   | First Aid  |
| Digital Thermometer |            |
| Mystery Sample Pack |            |

<!-- page -->

## `LEFT JOIN` Safety Rules

**Watch out:**
- **Filtering a right-table column in `WHERE`:** Because `NULL = 'First Aid'` is `UNKNOWN`, any `WHERE right.col = ...` filter discards all `NULL`-extended rows and silently turns your `LEFT JOIN` into an `INNER JOIN`! Put right-table match filters inside `ON` (unless you intentionally want `WHERE right.id IS NULL`).

## Key Points
- `LEFT JOIN` keeps every row from the left table and fills unmatched right columns with `NULL`.
- `LEFT JOIN ... WHERE right.id IS NULL` finds unmatched parent rows (like `'Mobility'`).
- Filtering a right-table column in `WHERE` destroys `NULL`-extended rows — move right-table conditions into `ON`.
