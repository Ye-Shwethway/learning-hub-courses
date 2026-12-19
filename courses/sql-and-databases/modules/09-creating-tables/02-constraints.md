# Constraints

**Constraints** make the database itself enforce data quality rules on every `INSERT` and `UPDATE`:
- **`NOT NULL`** — forbids missing values.
- **`UNIQUE`** — forbids duplicate values in that column.
- **`CHECK (expr)`** — rejects any row where `expr` evaluates to false (e.g. `CHECK (price > 0)`).
- **`DEFAULT val`** — fills in `val` automatically when an `INSERT` omits that column.
- **`REFERENCES parent(id)`** — enforces a foreign key (with `PRAGMA foreign_keys = ON`).

<!-- page -->

## Worked Trace: Constraints Accepting Valid Rows & Rejecting Bad Ones

```sql
CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    sku TEXT NOT NULL UNIQUE,
    price REAL NOT NULL CHECK (price > 0),
    stock INTEGER NOT NULL DEFAULT 0
);

INSERT INTO products (id, sku, price) VALUES (1, 'MED-01', 12.50);
INSERT INTO products (id, sku, price, stock) VALUES (2, 'MED-02', 8.00, 15);
SELECT id, sku, price, stock FROM products ORDER BY id;
```

| id |  sku   | price | stock |
|----|--------|-------|-------|
|  1 | MED-01 |  12.5 |     0 |
|  2 | MED-02 |   8.0 |    15 |

Notice row 1 omitted `stock` and automatically received **`0`** from `DEFAULT 0`. Meanwhile, SQLite immediately rejects all three bad inserts:
- `(3, NULL, 5.00, 1)` → **`NOT NULL constraint failed: products.sku`**
- `(3, 'MED-01', 5.00, 1)` → **`UNIQUE constraint failed: products.sku`**
- `(3, 'MED-03', -2.00, 1)` → **`CHECK constraint failed: price > 0`**

<!-- page -->

## Foreign-Key Enforcement Trap

**Watch out:**
- **Forgetting `PRAGMA foreign_keys = ON;`:** Without it, SQLite parses `REFERENCES categories(id)` yet silently allows orphan rows like `category_id = 99`! Always enable `PRAGMA foreign_keys = ON;` at the top of a SQLite session.

## Key Points
- `NOT NULL`, `UNIQUE`, `CHECK`, `DEFAULT`, and `REFERENCES` guard table integrity at write time.
- Letting the database enforce constraints prevents bad rows from ever entering your tables.
