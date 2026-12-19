# Tables, Rows, and Columns

A relational database stores information in **tables** — grids where:
- Each **column** defines one attribute (such as `name` or `price`).
- Each **row** is one individual record (such as a single item on a shelf).

## Why Not One Giant Spreadsheet?

Imagine storing every sale together with the item name, department name, and department manager in one wide sheet. If a department changes its name, you would have to hunt down and edit hundreds of rows — and missing even one creates contradictory data.

Splitting information into focused tables (`departments`, `items`, `sales`) keeps every fact stored in **one place**.

## Running Your First SQL Statement

Every SQL statement ends with a semicolon (`;`). In SQLite you can even run a `SELECT` without a table to return literal values:

```sql
SELECT 'First Aid', 3;
```
