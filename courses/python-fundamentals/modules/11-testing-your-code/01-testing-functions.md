# Unit Testing Functions with `unittest`

Automated unit tests verify that a function works for normal inputs and edge cases — and keep proving it still works every time you refactor.

While many professional Python teams install third-party `pytest`, Python's built-in **`unittest`** module needs zero installation and teaches the exact same core concepts:

```python
import unittest

def format_city(city, country, population=None):
    base = f"{city.title()}, {country.title()}"
    if population is not None:
        return f"{base} - population {population}"
    return base

class TestFormatCity(unittest.TestCase):
    def test_city_country(self):
        self.assertEqual(format_city("santiago", "chile"), "Santiago, Chile")
```

Every test method inside a `unittest.TestCase` subclass must begin with `test_`.
