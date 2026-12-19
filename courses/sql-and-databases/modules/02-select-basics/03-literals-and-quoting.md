# Literals and Quoting

In standard SQL and SQLite:
- **String literals** use **single quotes**: `'First Aid'`. To put an apostrophe inside a string, double it: `'Nurse''s Kit'`.
- **Numbers** are written bare: `42`, `3.50`.
- **Identifiers** (table or column names that contain spaces or match reserved keywords) use **double quotes**: `"unit price"`.

## Concatenating Text: SQLite vs MySQL

> **Dialect note:** MySQL joins strings with `CONCAT(a, b)`. Standard SQL and **SQLite** use the `||` operator: `'Clinic' || ' ' || 'Shop'`.
