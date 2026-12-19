# Inheritance, `super()` & Composition

A child class inherits attributes and methods from a parent class by naming the parent in parentheses and calling `super().__init__(...)`:

```python
class Battery:
    def __init__(self, size=40):
        self.size = size

    def get_range(self):
        return 150 if self.size == 40 else 225

class ElectricCar(Car):
    def __init__(self, make, model, battery_size=40):
        super().__init__(make, model)
        self.battery = Battery(battery_size)  # composition!
```

Splitting complex subsystems (like `Battery` or `Privileges`) into their own helper classes keeps classes small and cohesive.
