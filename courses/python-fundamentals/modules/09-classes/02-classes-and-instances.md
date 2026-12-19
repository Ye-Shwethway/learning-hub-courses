# Default Attributes & Updating State Safely

Attributes do not all have to come from `__init__` parameters — you can set a default starting value directly inside `__init__` (such as `self.odometer_reading = 0`), then update it through **validated methods**:

```python
class Car:
    def __init__(self, make, model):
        self.make = make
        self.model = model
        self.odometer_reading = 0

    def update_odometer(self, mileage):
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
            return True
        return False

c = Car('Toyota', 'Corolla')
print(c.update_odometer(100))
print(c.update_odometer(50))
print(c.odometer_reading)
```

### Trace

1. `c.odometer_reading` starts at `0`.
2. `c.update_odometer(100)`: `100 >= 0` is `True` -> sets `odometer_reading = 100`, returns `True`.
3. `c.update_odometer(50)`: `50 >= 100` is `False` -> refuses rollback, returns `False`.
4. `c.odometer_reading` is still `100`.

> **Watch out:** Without `self.`, writing `odometer_reading = mileage` inside a method only creates a temporary local variable that disappears when the method returns — it never updates the instance!

<!-- page -->

## Key Points

- Initialize default state like `self.odometer_reading = 0` inside `__init__`.
- Guard state changes inside methods (`update_odometer`, `increment_odometer`) to enforce invariants.
