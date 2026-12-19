# Testing Functions With `unittest`

Writing automated tests proves your functions work today — and immediately alerts you if a future edit breaks them. (While *Python Crash Course* uses `pytest`, this standard-library pack uses Python's built-in **`unittest`** module, which works everywhere with zero extra installs.)

## Structure of a `unittest.TestCase`

1. Subclass `unittest.TestCase`.
2. Name every test method starting with **`test_`** — `unittest` automatically discovers and runs only methods whose names begin with `test_`.
3. Verify outcomes with **`self.assertEqual(actual, expected)`**.

```python
import unittest

def get_formatted_name(first, last, middle=''):
    if middle:
        return f'{first} {middle} {last}'.title()
    return f'{first} {last}'.title()

class TestFormattedName(unittest.TestCase):
    def test_first_last(self):
        self.assertEqual(get_formatted_name('ada', 'lovelace'), 'Ada Lovelace')

    def test_first_middle_last(self):
        self.assertEqual(get_formatted_name('wolfgang', 'mozart', 'amadeus'), 'Wolfgang Amadeus Mozart')
```

### Trace

1. `unittest` finds both methods (`test_first_last` and `test_first_middle_last`) because both start with `test_`.
2. Each calls `get_formatted_name(...)` and checks the exact returned string with `self.assertEqual(...)`.
3. If both match, the test suite reports `OK`.

> **Watch out:** Naming a test method `check_name(self)` (without the `test_` prefix) means `unittest` will **silently skip it**! Always start test method names with `test_`.

<!-- page -->

## Key Points

- Subclass `unittest.TestCase` and prefix every test method with `test_`.
- Use `self.assertEqual(actual, expected)` to check return values.
