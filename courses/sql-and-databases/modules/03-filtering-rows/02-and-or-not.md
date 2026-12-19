# AND, OR, and NOT

You combine conditions in `WHERE` using **`AND`**, **`OR`**, and **`NOT`**.
Crucially, **`AND` binds tighter than `OR`** (just like `*` binds tighter than `+` in arithmetic):

```text
A OR B AND C     means     A OR (B AND C)     <-- NOT (A OR B) AND C!
```

Always wrap `OR` branches in parentheses whenever you mix `AND` and `OR`.

<!-- page -->

## Worked Contrast: With vs Without Parentheses

Suppose you want items in department `2` **OR** `3` that cost under `$15.00`.

**WRONG (no parentheses — `AND` binds only to `department_id = 3`):**

```sql
SELECT name, department_id, printf('%.2f', price) AS price
FROM items
WHERE department_id = 2 OR department_id = 3 AND price < 15.00
ORDER BY id;
```

|        name         | department_id | price |
|---------------------|---------------|-------|
| Digital Thermometer |             2 | 14.50 |
| Pulse Oximeter      |             2 | 29.00 |
| Blood Pressure Cuff |             2 | 42.00 |
| Hand Sanitiser      |             3 | 5.00  |
| Nitrile Gloves      |             3 | 9.50  |
| Face Masks          |             3 | 7.00  |

Look at rows 5 and 6: **`Pulse Oximeter` (`$29.00`)** and **`Blood Pressure Cuff` (`$42.00`)** snuck in because `department_id = 2` bypassed `price < 15.00`!

**RIGHT (parentheses around the `OR`):**

```sql
SELECT name, department_id, printf('%.2f', price) AS price
FROM items
WHERE (department_id = 2 OR department_id = 3) AND price < 15.00
ORDER BY id;
```

|        name         | department_id | price |
|---------------------|---------------|-------|
| Digital Thermometer |             2 | 14.50 |
| Hand Sanitiser      |             3 | 5.00  |
| Nitrile Gloves      |             3 | 9.50  |
| Face Masks          |             3 | 7.00  |

Now only the 4 genuinely under-`$15.00` items from departments `2` and `3` appear.

<!-- page -->

## Precedence & Negation Traps

**Watch out:**
- **Omitting parentheses when mixing `AND` and `OR`:** The query still runs with zero errors — it just silently returns the wrong rows (6 rows instead of 4 above)!
- **Negating with `NOT`:** `NOT stock = 0` matches every row where `stock` is non-zero (and not `NULL`).

## Key Points
- `AND` has higher precedence than `OR`.
- Always parenthesize `(cond1 OR cond2) AND cond3` when combining `OR` with `AND`.
- `NOT` inverts a boolean condition (`NOT stock = 0`).
