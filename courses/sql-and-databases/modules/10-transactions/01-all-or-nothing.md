# Transactions: All or Nothing

Recording a shop sale actually requires **two** separate changes:
1. `INSERT` the new row into `sales`.
2. `UPDATE items SET stock = stock - qty` to deduct the sold units.

What if the power fails or an error happens between step 1 and step 2? You would have a recorded sale whose stock was never deducted!

A **transaction** wraps multiple statements into a single atomic unit:
- `BEGIN;` starts the transaction.
- `COMMIT;` makes **every** statement inside permanent together.
- `ROLLBACK;` undoes **every** statement since `BEGIN;` as if none of them happened.
