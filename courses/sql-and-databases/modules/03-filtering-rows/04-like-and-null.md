# LIKE and NULL

1. **`LIKE` pattern matching:** matches text using `%` (zero or more characters) and `_` (exactly one character). *(Dialect note: SQLite `LIKE` is case-insensitive for ASCII letters; PostgreSQL `LIKE` is case-sensitive and uses `ILIKE` for case-insensitive matching.)*
2. **Three-Valued Logic (`TRUE` / `FALSE` / `UNKNOWN`):** In SQL, `NULL` means *missing/unknown*, not zero or empty string. Any comparison with `NULL` (`= NULL`, `!= NULL`, `< NULL`) evaluates to **`UNKNOWN`**, and `WHERE` only keeps rows that evaluate to **`TRUE`**.

<!-- page -->

## Worked Traces: `LIKE`, `= NULL` vs `IS NULL`, and `NOT IN (..., NULL)`

1. **`LIKE` wildcard search:**

```sql
SELECT name FROM items WHERE name LIKE '%Bandage%' OR name LIKE '%Glove%' ORDER BY id;
```

|       name        |
|-------------------|
| Adhesive Bandages |
| Nitrile Gloves    |

2. **WRONG — `= NULL` returns ZERO rows:**

```sql
SELECT id, name FROM items WHERE department_id = NULL;
```

_(0 rows returned)_

3. **RIGHT — `IS NULL` finds the missing row:**

```sql
SELECT id, name FROM items WHERE department_id IS NULL;
```

| id |        name         |
|----|---------------------|
| 10 | Mystery Sample Pack |

4. **The silent `NOT IN` + `NULL` trap:**

```sql
SELECT id, name FROM departments WHERE id NOT IN (1, 2, NULL);
```

_(0 rows returned)_

Why 0 rows instead of `3` and `4`? Because `3 NOT IN (1, 2, NULL)` expands to `3 != 1 AND 3 != 2 AND 3 != NULL` → `TRUE AND TRUE AND UNKNOWN` → **`UNKNOWN`**! Every single row is dropped!

<!-- page -->

## Three-Valued Logic Traps

**Watch out:**
- **`= NULL` never matches anything:** Even `NULL = NULL` is `UNKNOWN`, not `TRUE`! Always test with `IS NULL` or `IS NOT NULL`.
- **`NOT IN` with a `NULL` in the list or subquery:** If a subquery like `WHERE id NOT IN (SELECT department_id FROM items)` returns even ONE `NULL`, the outer query silently returns **0 rows**! Use `WHERE department_id IS NOT NULL` inside the subquery, or prefer `NOT EXISTS` (Module 07).

## Key Points
- `LIKE` uses `%` (any characters) and `_` (single character).
- Test missing values exclusively with `IS NULL` / `IS NOT NULL` — never `= NULL`.
- `NOT IN` fails silently (returns 0 rows) whenever its list or subquery contains a `NULL`.
