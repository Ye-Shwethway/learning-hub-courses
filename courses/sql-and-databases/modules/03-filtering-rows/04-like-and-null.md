# LIKE and NULL

## Pattern Matching With `LIKE`

Use `LIKE` with two wildcards:
- `%` matches **zero or more** characters (`'Hand%'` matches `'Hand Sanitiser'`).
- `_` matches **exactly one** character.

## The Truth About `NULL`

`NULL` means **missing / unknown** — it is NOT `0` and NOT `''` (empty text). Because "unknown equals unknown" is still unknown, `WHERE department_id = NULL` **never matches any row**!

Always test for missing values with `IS NULL` or `IS NOT NULL`:

```sql
SELECT name
FROM items
WHERE department_id IS NULL;
```
