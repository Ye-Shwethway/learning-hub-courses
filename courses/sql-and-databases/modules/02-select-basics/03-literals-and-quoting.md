# Literals and Quoting

In SQLite (and standard ANSI SQL / PostgreSQL), you join strings using the **`||`** concatenation operator. *(Dialect note: MySQL uses `CONCAT(a, b)` by default instead of `||`.)*

```sql
SELECT 'Clinic Shop' || ': ' || 'Open' AS status;
```

<!-- page -->

## Worked Queries & Exact Result Tables

1. **Table-free concatenation:**

```sql
SELECT 'Clinic Shop' || ': ' || 'Open' AS status;
```

|      status       |
|-------------------|
| Clinic Shop: Open |

2. **Combining a literal prefix with a column:**

```sql
SELECT name, 'Dept: ' || name AS label FROM departments ORDER BY id;
```

|    name     |       label       |
|-------------|-------------------|
| First Aid   | Dept: First Aid   |
| Diagnostics | Dept: Diagnostics |
| Hygiene     | Dept: Hygiene     |
| Mobility    | Dept: Mobility    |

<!-- page -->

## Single Quotes vs Double Quotes

**Watch out:**
- **String quoting rule:** Always use **single quotes** (`'First Aid'`) for text values. In standard SQL, **double quotes** (`"name"`) mean a column or table *identifier*, not a string literal! While older SQLite builds sometimes fell back to treating unknown double-quoted tokens as strings, relying on double quotes for text is a notorious bug that fails in PostgreSQL and strict SQLite.
- **Concatenating with `NULL`:** `'Dept: ' || NULL` evaluates to `NULL` — any `NULL` operand turns the whole `||` expression into `NULL`.

## Key Points
- SQLite concatenates strings with `||` (MySQL uses `CONCAT(...)`).
- Use **single quotes** `'...'` for string values and **double quotes** `"..."` only for identifiers.
- Any `NULL` inside `||` produces `NULL`.
