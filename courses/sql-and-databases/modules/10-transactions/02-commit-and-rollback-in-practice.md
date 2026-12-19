# COMMIT and ROLLBACK in Practice

Inside a live SQLite script, `BEGIN;` opens a transaction, every `INSERT`/`UPDATE`/`DELETE` is staged tentatively, and either `COMMIT;` saves them or `ROLLBACK;` wipes them clean as if they never happened. Any statement executed *after* `ROLLBACK;` runs cleanly on the restored database.

<!-- page -->

## Worked Live Trace: `ROLLBACK` Restores State, Subsequent Write Lands

```sql
BEGIN;
INSERT INTO sales (id, item_id, qty, sold_on) VALUES (12, 2, 3, '2026-01-26');
UPDATE items SET stock = stock - 3 WHERE id = 2;
ROLLBACK;

INSERT INTO departments (id, name) VALUES (5, 'Wellness');

SELECT
    (SELECT COUNT(*) FROM sales) AS sales_cnt,
    (SELECT stock FROM items WHERE id = 2) AS item2_stock,
    (SELECT COUNT(*) FROM departments) AS dept_cnt;
```

Exact result from SQLite:

| sales_cnt | item2_stock | dept_cnt |
|-----------|-------------|----------|
|        10 |          25 |        5 |

Look at those three numbers:
- `sales_cnt` stayed **`10`** and `item2_stock` stayed **`25`** (both rolled-back writes vanished).
- `dept_cnt` became **`5`** (the standalone insert after `ROLLBACK;` committed normally).

<!-- page -->

## Uncommitted Transaction Traps

**Watch out:**
- **Leaving a transaction open without `COMMIT;`:** While a transaction stays open, other connections cannot see your uncommitted changes (and may block on write locks). If your session closes before `COMMIT;`, SQLite **automatically rolls back** all uncommitted changes — nothing persists!

## Key Points
- `ROLLBACK;` cleanly reverses every statement executed since `BEGIN;`.
- Always end every open transaction explicitly with `COMMIT;` or `ROLLBACK;`.
- Closing a connection with an open transaction automatically rolls it back.
