# Merging Tables (`merge`) & Stacking (`concat`)

- **`pd.merge(left, right, on="id", how="left")`** joins two tables horizontally on a shared key column (like SQL `INNER JOIN` or `LEFT JOIN`).
- **`pd.concat([df_jan, df_feb], ignore_index=True)`** stacks tables with matching columns vertically into one table (never use removed `.append()`).
