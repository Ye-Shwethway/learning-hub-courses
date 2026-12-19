# The Sample Database

Throughout this course we will query one small, invented **Clinic Shop** database made of three tables you can hold in your head:

### 1. `departments` (4 rows)
| id | name |
|---:|---|
| 1 | First Aid |
| 2 | Diagnostics |
| 3 | Hygiene |
| 4 | Mobility |

### 2. `items` (10 rows)
| id | name | department_id | price | stock |
|---:|---|---:|---:|---:|
| 1 | Adhesive Bandages | 1 | 3.50 | 40 |
| 2 | Gauze Pads | 1 | 4.25 | 25 |
| 3 | Antiseptic Spray | 1 | 6.00 | 15 |
| 4 | Digital Thermometer | 2 | 14.50 | 12 |
| 5 | Pulse Oximeter | 2 | 29.00 | 8 |
| 6 | Blood Pressure Cuff | 2 | 42.00 | 5 |
| 7 | Hand Sanitiser | 3 | 5.00 | 30 |
| 8 | Nitrile Gloves | 3 | 9.50 | 20 |
| 9 | Face Masks | 3 | 7.00 | 0 |
| 10 | Mystery Sample Pack | NULL | 2.00 | 10 |

### 3. `sales` (10 rows)
Columns: `id`, `item_id`, `qty`, `sold_on` (`'2026-01-05'` through `'2026-01-20'`).

Notice two intentional details: `Mobility` (`id = 4`) has no items yet, and `Mystery Sample Pack` has a `NULL` `department_id`. They will make joins and `NULL` handling crystal clear later!
