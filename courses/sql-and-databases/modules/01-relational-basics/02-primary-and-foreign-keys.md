# Primary and Foreign Keys

When information is split across tables, two kinds of keys link them together:

- **Primary Key (`PRIMARY KEY`)**: uniquely identifies every row in its own table (no duplicates, no `NULL`). In our shop, `departments.id` uniquely identifies each department.
- **Foreign Key (`REFERENCES`)**: a column in one table that points to a primary key in another table. In `items`, `department_id` points to `departments.id`.

## One-to-Many Relationships

One department (such as `First Aid`, `id = 1`) can have **many** items pointing to it (`Adhesive Bandages`, `Gauze Pads`, `Antiseptic Spray`), while each item belongs to at most one department. That is a **one-to-many** relationship.

> **SQLite vs MySQL note:** SQLite uses `INTEGER PRIMARY KEY` for an auto-incrementing row ID, whereas MySQL writes `INT AUTO_INCREMENT PRIMARY KEY`.
