# INSERT

**`INSERT INTO table (col1, col2, ...) VALUES (val1, val2, ...);`** adds one or more new rows to a table. You can insert multiple rows in a single statement by separating value tuples with commas:

```sql
INSERT INTO items (id, name, department_id, price, stock) VALUES
    (11, 'Ice Pack', 1, 8.00, 15),
    (12, 'Saline Rinse', 1, 5.50, 20);
```

<!-- page -->

## Worked Before/After Trace: Inserting a New Department

**Before (`4` rows):**

| id |    name     |
|----|-------------|
|  1 | First Aid   |
|  2 | Diagnostics |
|  3 | Hygiene     |
|  4 | Mobility    |

**Statement:**

```sql
INSERT INTO departments (id, name) VALUES (5, 'Wellness');
```

**After (`5` rows):**

| id |    name     |
|----|-------------|
|  1 | First Aid   |
|  2 | Diagnostics |
|  3 | Hygiene     |
|  4 | Mobility    |
|  5 | Wellness    |

<!-- page -->

## Column-List & Constraint Traps

**Watch out:**
- **Omitting the column list (`INSERT INTO departments VALUES (5, 'Wellness')`):** It works today only because you guessed the exact column order. If someone later adds or reorders a column, an unlisted `INSERT` either crashes or puts values in the wrong columns! Always list column names explicitly.
- **Duplicate primary key or missing parent foreign key:** Inserting an existing `id` or a nonexistent `department_id` raises a constraint error and aborts the insert.

## Key Points
- Always specify explicit column names in `INSERT INTO table (cols) VALUES (...)`.
- Multi-row inserts separate value tuples with commas.
