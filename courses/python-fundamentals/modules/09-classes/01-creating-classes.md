# Creating & Using Classes

A **class** defines a blueprint for objects that bundle data (**attributes**) and behavior (**methods**):

```python
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def sit(self):
        return f"{self.name} is now sitting."

my_dog = Dog("Willie", 6)
print(my_dog.sit())
```

- Class names use `CapitalizedWords` (`PascalCase`) by convention.
- `__init__` runs automatically whenever a new instance is created.
- `self` is the explicit first parameter of every instance method and refers to the current object.
