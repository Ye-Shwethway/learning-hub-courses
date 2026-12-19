# Strings & f-Strings

Strings in Python are **immutable** — every string method returns a **new** string without changing the original.

## Cleaning & Formatting With Methods and f-Strings

- `.strip()` removes leading and trailing whitespace; `.title()`, `.upper()`, and `.lower()` change casing.
- Prefix a string with `f` (`f"Hello, {name}!"`) to embed variables or expressions inside `{...}`:

```python
first = '  ada '
last = 'lovelace '
full = f'{first.strip().title()} {last.strip().title()}'
print(full)
```

### Trace

1. `first.strip().title()` turns `'  ada '` into `'Ada'`.
2. `last.strip().title()` turns `'lovelace '` into `'Lovelace'`.
3. The f-string joins them with a space -> prints `Ada Lovelace`.

<!-- page -->

## Trimming Prefixes/Suffixes, Replacing & Splitting

- `.removeprefix('https://')` and `.removesuffix('.html')` strip an exact prefix or suffix if present (leaving the string untouched if not).
- `.replace(old, new)` swaps every occurrence of `old` for `new`.
- `.split()` splits text on whitespace into a list of words; `.splitlines()` splits multi-line text into a list of lines.

```python
url = 'https://docs.python.org/index.html'
clean = url.removeprefix('https://').removesuffix('.html')
print(clean)
print('one two three'.replace('two', '2').split())
```

### Trace

1. `removeprefix('https://')` produces `'docs.python.org/index.html'`.
2. `removesuffix('.html')` produces `'docs.python.org/index'` -> prints it.
3. `'one two three'.replace('two', '2')` produces `'one 2 three'`, and `.split()` produces `['one', '2', 'three']`.

> **Watch out:** Forgetting the leading `f` in `f"Hello, {name}!"` prints the literal text `Hello, {name}!` instead of substituting `name`.

<!-- page -->

## Key Points

- Use `f"{expr}"` for readable string formatting.
- String methods (`.strip()`, `.title()`, `.removeprefix()`, `.removesuffix()`, `.replace()`, `.split()`, `.splitlines()`) return new strings.
