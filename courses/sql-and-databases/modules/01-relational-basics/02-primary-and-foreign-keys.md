# Primary and Foreign Keys

Relational databases avoid copying the same text (like `'First Aid'`) into hundreds of rows by splitting data across linked tables using **keys**:

- **Primary Key (`PRIMARY KEY`):** a column (like `departments.id`) that uniquely identifies every row in its table and can never be `NULL` or duplicated.
- **Foreign Key (`REFERENCES`):** a column in a child table (like `items.department_id`) whose value points to a primary key in a parent table (`departments.id`).

**Referential integrity** (enforced in SQLite via `PRAGMA foreign_keys = ON;`) guarantees that every non-`NULL` foreign key points to a real parent row.

<!-- page -->

## Worked Trace: Linking Keys & the Orphan Foreign-Key Trap

Parent table **`departments`** (primary key = `id`):

| id |    name     |
|----|-------------|
|  1 | First Aid   |
|  2 | Diagnostics |
|  3 | Hygiene     |
|  4 | Mobility    |

Child table **`items`** (foreign key = `department_id` → `departments.id`):

```sql
SELECT id, name, department_id FROM items WHERE id IN (1, 4, 7, 10) ORDER BY id;
```

| id |        name         | department_id |
|----|---------------------|---------------|
|  1 | Adhesive Bandages   |             1 |
|  4 | Digital Thermometer |             2 |
|  7 | Hand Sanitiser      |             3 |
| 10 | Mystery Sample Pack |               |

Trace the links:
- `Adhesive Bandages` has `department_id = 1` → links to `departments.id = 1` (`First Aid`).
- `Digital Thermometer` has `department_id = 2` → links to `departments.id = 2` (`Diagnostics`).
- `Mystery Sample Pack` has `department_id = NULL` (unassigned — allowed unless `NOT NULL` is set).
- **Orphan foreign key (forbidden!):** Attempting to insert `(11, 'Ghost Item', 99, 5.00, 1)` fails with `FOREIGN KEY constraint failed` because no row in `departments` has `id = 99`!

<!-- page -->

## SQLite Foreign-Key Gotcha

**Watch out:**
- **SQLite defaults `foreign_keys` to `OFF`:** Unlike MySQL (InnoDB) or PostgreSQL, SQLite does not enforce foreign-key constraints on a new connection unless `PRAGMA foreign_keys = ON;` is executed. Our course harness enables it automatically so orphan keys are always caught.

## Key Points
- A **primary key** uniquely identifies each row in its table.
- A **foreign key** references a primary key in another table to link related records without duplicating text.
- Referential integrity rejects **orphan** foreign keys (like `department_id = 99`) that have no matching parent row.
