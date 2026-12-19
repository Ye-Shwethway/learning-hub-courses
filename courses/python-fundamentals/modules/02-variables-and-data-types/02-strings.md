# Working with Strings & f-Strings

Strings are sequences of characters enclosed in single (`'...'`) or double (`"..."`) quotes. Using one kind of quote lets you include the other inside the string without escaping.

## Common String Methods

- `.title()`, `.upper()`, `.lower()` change letter casing.
- `.strip()`, `.lstrip()`, `.rstrip()` remove surrounding whitespace.
- `.removeprefix("https://")` and `.removesuffix(".txt")` cleanly trim known prefixes or suffixes.

## f-Strings (Formatted String Literals)

Prefix a string with `f` to embed expressions inside `{...}`:

```python
first = "ada"
last = "lovelace"
full = f"{first.title()} {last.title()}"
print(full)  # Ada Lovelace
```
