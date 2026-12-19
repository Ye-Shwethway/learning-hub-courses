# UPDATE

**`UPDATE table SET col = new_val WHERE condition;`** modifies existing rows that match `WHERE`. You can also compute the new value from the current column value (for example `SET price = price + 1.00`).

<!-- page -->

## Worked Before/After Trace: Targeted `UPDATE` vs No-`WHERE` Disaster

**Before (items 8, 9, 10):**

| id |        name         | stock |
|----|---------------------|-------|
|  8 | Nitrile Gloves      |    20 |
|  9 | Face Masks          |     0 |
| 10 | Mystery Sample Pack |    10 |

**RIGHT — `WHERE id = 9` updates exactly `1` row (`Face Masks`: `0 → 10`); the other 9 rows stay untouched:**

```sql
UPDATE items SET stock = 10 WHERE id = 9;
```

| id |        name         | stock |
|----|---------------------|-------|
|  8 | Nitrile Gloves      |    20 |
|  9 | Face Masks          |    10 |
| 10 | Mystery Sample Pack |    10 |

**DISASTER — omitting `WHERE` overwrites ALL `10` rows in `items`!**

```sql
UPDATE items SET stock = 10;   -- ALL 10 rows overwritten!
```

| id |        name         | stock |
|----|---------------------|-------|
|  8 | Nitrile Gloves      |    10 |
|  9 | Face Masks          |    10 |
| 10 | Mystery Sample Pack |    10 |

<!-- page -->

## The Golden `UPDATE` Safety Habit

**Watch out:**
- **Updating without `WHERE`:** SQLite executes `UPDATE items SET stock = 10;` without warning and silently destroys the stock counts of all 10 items! **Always run a `SELECT` with the exact same `WHERE` clause first** to verify which rows will be touched before running `UPDATE`.

## Key Points
- `UPDATE table SET col = expr WHERE condition;` modifies only matching rows.
- Omitting `WHERE` updates every single row in the table.
- Preview your `WHERE` condition with `SELECT` before executing `UPDATE`.
