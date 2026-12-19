# Subqueries in FROM (Derived Tables)

A subquery inside `FROM` acts like a temporary table built on the fly — called a **derived table**:

```sql
SELECT item_id, total_qty
FROM (
    SELECT item_id, SUM(qty) AS total_qty
    FROM sales
    GROUP BY item_id
) AS totals
WHERE total_qty >= 4;
```

Derived tables shine whenever you need **two stages of aggregation** — for example, computing each department's average price first, and then taking `MAX(avg_price)` over those department averages.
