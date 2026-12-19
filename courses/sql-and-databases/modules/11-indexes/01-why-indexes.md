# Why Indexes Matter

Without an index, finding `WHERE sold_on = '2026-01-10'` forces SQLite to perform a **full table scan** (`SCAN sales`) — reading every single row in the table one by one.

An **index** is a sorted B-tree lookup structure (like the index at the back of a textbook) that lets SQLite jump directly to matching rows (`SEARCH sales USING INDEX ...`) in logarithmic time.

## The Trade-Off

Indexes are not free:
- Every index consumes extra disk/memory space.
- Every `INSERT`, `UPDATE`, or `DELETE` on the table must also update every index on that table.

So you index columns you **frequently filter or join on** — never blindly index every column.
