# Arbitrary Arguments: `*args` and `**kwargs`

Sometimes you do not know in advance how many arguments a caller will pass. Python provides two clean collectors:

## `*args`: Collecting Extra Positional Arguments as a Tuple

A single `*` before a parameter name (`*items`) packs all extra positional arguments into a **tuple**:

```python
def summarize_sandwich(*items):
    if not items:
        return 'Plain sandwich'
    return 'Sandwich with: ' + ', '.join(items)

print(summarize_sandwich())
print(summarize_sandwich('egg', 'cheese'))
```

### Trace

1. `summarize_sandwich()` binds `items = ()` (empty tuple, falsy) -> returns `'Plain sandwich'`.
2. `summarize_sandwich('egg', 'cheese')` binds `items = ('egg', 'cheese')` -> joins and prints `Sandwich with: egg, cheese`.

<!-- page -->

## `**kwargs`: Collecting Extra Keyword Arguments as a Dict

A double `**` (`**options`) packs any extra `key=value` keyword arguments into a **dictionary**:

```python
def make_car(manufacturer, model, **options):
    car = {'manufacturer': manufacturer, 'model': model}
    car.update(options)
    return car

print(make_car('toyota', 'prius', color='blue', hybrid=True))
```

### Trace

1. `manufacturer = 'toyota'`, `model = 'prius'`, `options = {'color': 'blue', 'hybrid': True}`.
2. `car.update(options)` merges the extra keys in -> prints `{'manufacturer': 'toyota', 'model': 'prius', 'color': 'blue', 'hybrid': True}`.

> **Watch out:** `*args` always produces a `tuple` and `**kwargs` always produces a `dict`. If you combine them, the required order is `(regular, *args, **kwargs)`.

<!-- page -->

## Key Points

- `*items` collects any number of positional arguments into a `tuple`.
- `**options` collects any number of keyword arguments into a `dict`.
