# Creating Classes & Instances

A **class** (`class Restaurant:`) is a blueprint for creating **instances** (objects) that bundle data (**attributes**) and behaviour (**methods**).

## `__init__` and `self`

Python calls `__init__(self, ...)` automatically whenever you instantiate a class. The first parameter `self` always refers to the specific instance being created or called:

```python
class Restaurant:
    def __init__(self, name, cuisine_type):
        self.name = name
        self.cuisine_type = cuisine_type

    def describe(self):
        return f'{self.name} serves {self.cuisine_type}.'

shop = Restaurant('Lotus', 'noodles')
print(shop.describe())
```

### Trace

1. `Restaurant('Lotus', 'noodles')` creates a new object and runs `__init__(shop, 'Lotus', 'noodles')`.
2. `self.name = 'Lotus'` and `self.cuisine_type = 'noodles'` store both attributes on `shop`.
3. `shop.describe()` passes `shop` as `self` automatically -> prints `Lotus serves noodles.`.

> **Watch out:** Forgetting `self` as the first parameter of a method (`def describe():`) raises a `TypeError: describe() takes 0 positional arguments but 1 was given` as soon as you call `shop.describe()`.

<!-- page -->

## Key Points

- Define classes in `PascalCase` (`class User:`).
- Initialize attributes inside `def __init__(self, ...):`.
- Every instance method takes `self` first and accesses attributes via `self.attr`.
