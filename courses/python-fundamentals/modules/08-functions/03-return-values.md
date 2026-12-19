# Returning Values, Optional Args & Dictionaries

Functions become far more composable when they **return** data (strings, numbers, dicts, lists) instead of only printing it:

```python
def build_person(first, last, age=None):
    person = {"first": first, "last": last}
    if age is not None:
        person["age"] = age
    return person
```

Using `None` as a default makes an argument optional without guessing a fake value.
