# Inheritance, `super()` & Composition

## Subclassing, `super().__init__()` & Overriding

When a specialized class shares behavior with a parent class, inherit from it with `class Child(Parent):` and initialize the parent's attributes with **`super().__init__(...)`**. You can also **override** any parent method by defining a method with the same name in the child:

```python
class Restaurant:
    def __init__(self, name, cuisine_type):
        self.name = name
        self.cuisine_type = cuisine_type

    def describe(self):
        return f'{self.name} ({self.cuisine_type})'

class IceCreamStand(Restaurant):
    def __init__(self, name, flavors):
        super().__init__(name, 'ice cream')
        self.flavors = list(flavors)

    def list_flavors(self):
        return ', '.join(self.flavors)

stand = IceCreamStand('Frosty', ['vanilla', 'mango'])
print(stand.describe())
print(stand.list_flavors())
```

### Trace

1. `IceCreamStand('Frosty', ['vanilla', 'mango'])` calls `super().__init__('Frosty', 'ice cream')`, setting `self.name` and `self.cuisine_type`.
2. `stand.describe()` inherits `Restaurant.describe()` -> prints `Frosty (ice cream)`.
3. `stand.list_flavors()` joins the flavors -> prints `vanilla, mango`.

<!-- page -->

## Composition: Objects as Attributes

Instead of stuffing every detail into one giant class, break complex sub-components into their own class (like `Battery`) and store an instance as an attribute (`self.battery = Battery()`):

```python
class Battery:
    def __init__(self, size=40):
        self.size = size

    def get_range(self):
        return 150 if self.size == 40 else 225

class Vehicle:
    def __init__(self, make, model):
        self.make = make
        self.model = model

class ElectricCar(Vehicle):
    def __init__(self, make, model):
        super().__init__(make, model)
        self.battery = Battery()

ev = ElectricCar('Nissan', 'Leaf')
print(ev.battery.get_range())
```

### Trace

1. `ElectricCar('Nissan', 'Leaf')` calls `super().__init__` and attaches a fresh `Battery(size=40)` to `self.battery`.
2. `ev.battery.get_range()` checks `self.size == 40` -> returns and prints `150`.

> **Watch out:** Inside `super().__init__(...)`, do **not** pass `self` — `super()` binds `self` automatically!

<!-- page -->

## Key Points

- `class Child(Parent):` inherits attributes and methods; call `super().__init__(...)` to run the parent initializer.
- Redefining a parent method name in the child **overrides** it.
- Use **composition** (`self.battery = Battery()`) to keep large classes modular and readable.
