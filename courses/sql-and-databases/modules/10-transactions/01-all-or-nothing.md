# All or Nothing

Recording a sale requires **two** separate writes:
1. `INSERT INTO sales ...` (record that 5 bandages were sold)
2. `UPDATE items SET stock = stock - 5 WHERE id = 1;` (deduct 5 from inventory)

If the server crashes or a constraint fails between statement 1 and statement 2, your database is left corrupted: the sale is recorded, yet inventory was never deducted!

A **transaction** wraps both writes into a single **all-or-nothing** unit:
- **`BEGIN;`** starts the transaction.
- **`COMMIT;`** makes every change in the transaction permanent together.
- **`ROLLBACK;`** undoes every change since `BEGIN;`, restoring the exact starting state.

<!-- page -->

## Worked State Trace: `ROLLBACK` vs `COMMIT`

**Initial state (`sales` = 10 rows, `item 1 stock` = 40):**

| sale_rows | item1_stock |
|-----------|-------------|
|        10 |          40 |

- **During transaction (after step 1, before step 2):** `sales` has 11 rows, `item 1 stock` is still `40` (uncommitted).
- **If step 2 fails → `ROLLBACK;`:** SQLite undoes step 1 and restores **`sale_rows = 10`, `item1_stock = 40`**.
- **If both steps succeed → `COMMIT;`:** both changes land permanently together:

```sql
BEGIN;
INSERT INTO sales (id, item_id, qty, sold_on) VALUES (11, 1, 5, '2026-01-25');
UPDATE items SET stock = stock - 5 WHERE id = 1;
COMMIT;
```

| sale_rows | item1_stock |
|-----------|-------------|
|        11 |          35 |

<!-- page -->

## Transaction Atomicity Trap

**Watch out:**
- **Running multi-step writes in autocommit mode:** Without `BEGIN; ... COMMIT;`, SQLite commits each statement immediately on its own — so a failure on statement 2 leaves statement 1 permanently committed in a half-finished state!

## Key Points
- A transaction groups related writes so either **all** succeed (`COMMIT`) or **none** take effect (`ROLLBACK`).
- Wrap paired operations like recording a sale + deducting stock inside `BEGIN; ... COMMIT;`.
