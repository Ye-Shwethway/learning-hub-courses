# Positional, Keyword & Default Arguments

Python lets callers pass arguments in several flexible ways:

- **Positional arguments**: matched by order (`describe_pet("hamster", "harry")`).
- **Keyword arguments**: matched by parameter name (`describe_pet(pet_name="harry", animal_type="hamster")`), so order does not matter.
- **Default values**: parameters with defaults must come **after** required parameters:

```python
def make_shirt(size="large", message="I love Python"):
    return f"{size.upper()}: {message}"
```
