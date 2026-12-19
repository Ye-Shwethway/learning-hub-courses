# `if-elif-else` Chains & Independent Checks

Use `if-elif-else` when **at most one** branch should run:

```python
if age < 4:
    price = 0
elif age < 18:
    price = 25
elif age < 65:
    price = 40
else:
    price = 20
```

When **multiple** conditions can be true at the same time (such as checking several requested pizza toppings), use independent `if` statements instead of `elif`.
