# Using `if` Statements with Lists

Combining `for` loops with `if` lets you handle special items, guard against empty lists, and compare two lists cleanly:

```python
if not requested_toppings:
    print("Making a plain pizza.")
else:
    for topping in requested_toppings:
        if topping in available_toppings:
            print(f"Adding {topping}.")
        else:
            print(f"Sorry, we don't have {topping}.")
```

In Python, an empty list `[]` evaluates to `False` in a boolean context (`if items:` is `True` only when at least one element exists).
