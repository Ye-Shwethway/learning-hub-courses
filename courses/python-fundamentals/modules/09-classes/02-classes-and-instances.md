# Working with Instances & Default Attributes

An attribute can start with a default value inside `__init__` without needing a parameter (for example, `self.odometer_reading = 0`).

Updating attributes through **methods** lets you enforce invariants — such as refusing to roll back an odometer:

```python
class Car:
    def __init__(self, make, model):
        self.make = make
        self.model = model
        self.odometer_reading = 0

    def update_odometer(self, mileage):
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
```
