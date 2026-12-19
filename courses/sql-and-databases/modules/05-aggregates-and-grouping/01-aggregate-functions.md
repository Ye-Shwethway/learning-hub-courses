# Aggregate Functions

Aggregate functions collapse many rows into a single summary value:
- **`COUNT(*)`** counts **every row**, including rows with `NULL` values.
- **`COUNT(col)`** counts only rows where `col IS NOT NULL`.
- **`COUNT(DISTINCT col)`** counts unique non-`NULL` values in `col`.
- **`SUM(col)`**, **`AVG(col)`**, **`MIN(col)`**, and **`MAX(col)`** all **ignore `NULL`s**.

<!-- page -->

## Worked Traces: Three `COUNT`s & `AVG` Ignoring `NULL`s

1. **Three different counts on `items` (10 rows, 1 `NULL` `department_id`, 3 unique departments `1, 2, 3`):**

```sql
SELECT
    COUNT(*) AS all_rows,
    COUNT(department_id) AS non_null_dept,
    COUNT(DISTINCT department_id) AS distinct_depts
FROM items;
```

| all_rows | non_null_dept | distinct_depts |
|----------|---------------|----------------|
|       10 |             9 |              3 |

- `all_rows = 10` (every item, including `Mystery Sample Pack`).
- `non_null_dept = 9` (skips `Mystery Sample Pack` because its `department_id` is `NULL`).
- `distinct_depts = 3` (unique non-`NULL` values `(1, 2, 3)`).

2. **How `AVG` ignores `NULL`s on `(10.0, 20.0, NULL)`:**

```sql
SELECT SUM(v) AS total, COUNT(*) AS rows_all, COUNT(v) AS non_null, AVG(v) AS avg_val FROM demo;
```

| total | rows_all | non_null | avg_val |
|-------|----------|----------|---------|
|  30.0 |        3 |        2 |    15.0 |

Notice `AVG` divides `30.0 / 2 = 15.0` (by `non_null`), **not** `30.0 / 3 = 10.0`!

3. **Price summary on `items`:**

```sql
SELECT printf('%.2f', MIN(price)) AS min_p, printf('%.2f', MAX(price)) AS max_p, printf('%.2f', AVG(price)) AS avg_p
FROM items;
```

| min_p | max_p | avg_p |
|-------|-------|-------|
| 2.00  | 42.00 | 12.28 |

<!-- page -->

## Aggregate `NULL` Traps

**Watch out:**
- **`COUNT(col)` vs `COUNT(*)`:** On `items`, `COUNT(department_id)` returns `9` while `COUNT(*)` returns `10`. Use `COUNT(*)` when you want total rows and `COUNT(col)` when you want populated values.
- **`AVG` denominator excludes `NULL`s:** If missing prices should count as `0`, wrap with `AVG(COALESCE(price, 0))` — otherwise `AVG` silently drops the `NULL` rows from the denominator.

## Key Points
- `COUNT(*)` counts all rows; `COUNT(col)` skips `NULL`s; `COUNT(DISTINCT col)` counts unique non-`NULL` values.
- `SUM`, `AVG`, `MIN`, and `MAX` all ignore `NULL` values.
