# Testing Classes & Fixtures with `setUp()`

When several test methods need a fresh instance of the same class, define a **`setUp(self)`** method on your `unittest.TestCase` subclass (the standard-library equivalent of a `pytest` fixture):

```python
class TestEmployee(unittest.TestCase):
    def setUp(self):
        self.employee = Employee("Ada", "Lovelace", 60000)

    def test_give_default_raise(self):
        self.employee.give_raise()
        self.assertEqual(self.employee.salary, 65000)
```

`unittest` runs `setUp()` fresh **before every single `test_*` method**, guaranteeing tests never leak state into each other.
