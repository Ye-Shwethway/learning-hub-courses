# Using `while` Loops with Lists & Dictionaries

You should **not** modify a list's length while iterating over it with a `for` loop. A `while` loop handles list mutations cleanly:

## Moving Items Between Lists

```python
unconfirmed = ["alice", "brian", "candace"]
confirmed = []
while unconfirmed:
    user = unconfirmed.pop(0)
    confirmed.append(user)
```

## Removing All Instances of a Value

```python
while "pastrami" in orders:
    orders.remove("pastrami")
```
