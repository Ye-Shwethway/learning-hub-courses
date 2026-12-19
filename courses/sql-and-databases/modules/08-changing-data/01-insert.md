# INSERT

`INSERT INTO` adds new rows to a table. Always list the target columns explicitly so your statement never breaks if a column is added later:

```sql
INSERT INTO departments (id, name)
VALUES (5, 'Wellness');
```

You can insert multiple rows in one statement by separating value tuples with commas:

```sql
INSERT INTO items (id, name, department_id, price, stock)
VALUES
    (11, 'Ice Pack', 1, 8.00, 15),
    (12, 'Saline Rinse', 1, 5.50, 20);
```
