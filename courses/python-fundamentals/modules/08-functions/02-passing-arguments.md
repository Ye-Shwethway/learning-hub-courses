# Positional, Keyword & Default Arguments

Callers can pass arguments **by position** (`describe_city('yangon', 'myanmar')`) or **by keyword** (`describe_city(country='japan', city='kyoto')`).

## Default Parameter Values & Parameter Ordering

Give a parameter a default value (`country='myanmar'`) so callers can omit it. **Rule:** every parameter with a default value must come **after** all parameters without defaults!

```python
def describe_city(city, country='myanmar'):
    return f'{city.title()} is in {country.title()}.'

print(describe_city('mandalay'))
print(describe_city('kyoto', country='japan'))
```

### Trace

1. `describe_city('mandalay')` uses the default `country='myanmar'` -> prints `Mandalay is in Myanmar.`.
2. `describe_city('kyoto', country='japan')` overrides `country` -> prints `Kyoto is in Japan.`.

> **Watch out:** Writing `def greet(prefix='Hi', name):` (default before non-default) is a `SyntaxError` in Python. Always put required parameters first!

<!-- page -->

## Key Points

- Pass arguments positionally or by keyword (`size='medium'`).
- Parameters with default values must always appear **after** required parameters.
