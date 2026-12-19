# Testing Classes & `setUp()`

When testing a class across several `test_*` methods, creating the same object over and over repeats boilerplate. Define a **`setUp(self)`** method on your `unittest.TestCase` instead!

## How `setUp(self)` Works

`unittest` runs `setUp(self)` **fresh before EVERY single `test_*` method**, so each test starts with a clean, isolated instance that cannot leak state into the next test:

```python
import unittest

class AnonymousSurvey:
    def __init__(self, question):
        self.question = question
        self.responses = []

    def store_response(self, response):
        self.responses.append(response)

class TestSurvey(unittest.TestCase):
    def setUp(self):
        self.survey = AnonymousSurvey('Favorite language?')

    def test_single_response(self):
        self.survey.store_response('Python')
        self.assertIn('Python', self.survey.responses)

    def test_multiple_responses(self):
        for lang in ['Python', 'Dart']:
            self.survey.store_response(lang)
        self.assertEqual(self.survey.responses, ['Python', 'Dart'])
```

### Trace

1. Before `test_single_response`, `setUp()` creates a fresh `self.survey` with `responses = []`. The test appends `'Python'` and passes `assertIn`.
2. Before `test_multiple_responses`, `setUp()` runs **again**, creating a brand-new `self.survey` with `responses = []` (no leftover `'Python'` from test 1!). It appends `'Python'` and `'Dart'` and passes `assertEqual`.

> **Watch out:** Notice the camelCase spelling `setUp` (capital `U`!). Writing `setup` in all lowercase means `unittest` will **never call it** and your tests will fail with `AttributeError`.

<!-- page -->

## Key Points

- `setUp(self)` runs fresh before **every** `test_*` method, giving each test an isolated fixture.
- Use `self.assertIn(item, collection)` and `self.assertEqual(a, b)` to verify class state.
