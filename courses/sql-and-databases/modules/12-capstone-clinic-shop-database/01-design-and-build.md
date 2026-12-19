# Design and Build the Register

In this 3-part capstone, you design, query, and report on a complete clinic shop database in native SQLite.

### Worked Mini-Schema Sketch (Keys Marked)

```text
shelves   [PK: id] (label UNIQUE NOT NULL)
   ^
   | FK: shelf_id
products  [PK: id] (name NOT NULL, unit_price REAL CHECK (unit_price > 0))
   ^
   | FK: product_id
receipts  [PK: id] (qty INTEGER CHECK (qty > 0), sold_on TEXT NOT NULL)
```

With `PRAGMA foreign_keys = ON;`, always insert **parents before children**: `shelves` first → `products` second → `receipts` last!

<!-- page -->

## Worked Mini-Build & Exact Result Table

```sql
CREATE TABLE shelves (id INTEGER PRIMARY KEY, label TEXT NOT NULL UNIQUE);
CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    shelf_id INTEGER NOT NULL REFERENCES shelves(id),
    name TEXT NOT NULL,
    unit_price REAL NOT NULL CHECK (unit_price > 0)
);
CREATE TABLE receipts (
    id INTEGER PRIMARY KEY,
    product_id INTEGER NOT NULL REFERENCES products(id),
    qty INTEGER NOT NULL CHECK (qty > 0),
    sold_on TEXT NOT NULL
);

INSERT INTO shelves VALUES (1, 'Aisle A'), (2, 'Aisle B');
INSERT INTO products VALUES (1, 1, 'Bandage Roll', 3.00), (2, 1, 'Ice Pack', 7.50), (3, 2, 'Thermometer', 15.00);
INSERT INTO receipts VALUES (1, 1, 4, '2026-02-01'), (2, 3, 1, '2026-02-02');
```

Joining all three tables confirms the seeded register:

|  shelf  |   product    | price | qty |  sold_on   |
|---------|--------------|-------|-----|------------|
| Aisle A | Bandage Roll | 3.00  |   4 | 2026-02-01 |
| Aisle B | Thermometer  | 15.00 |   1 | 2026-02-02 |

<!-- page -->

## Build-Order Traps

**Watch out:**
- **Inserting child rows before parent rows:** Inserting into `receipts` before `products` exists raises `FOREIGN KEY constraint failed`! Always create and populate parent tables first.
- **Forgetting `CHECK (unit_price > 0)`:** Without the `CHECK`, a typo like `-5.00` enters the register silently.

## Key Points
- Model parent-child relationships with `PRIMARY KEY` and `REFERENCES`.
- Guard business rules (`unit_price > 0`, `qty > 0`, `UNIQUE` labels) directly in `CREATE TABLE`.
- Always insert parent rows (`shelves` → `products`) before child rows (`receipts`).
